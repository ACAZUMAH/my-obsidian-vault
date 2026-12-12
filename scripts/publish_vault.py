#!/usr/bin/env python3
"""Commit and push exactly the named vault files behind secret-scan and validation gates.

The vault is a public repository that several agents edit at once in one working
tree. This command therefore never stages "everything dirty". It builds the commit
in a private index from HEAD plus only the named paths, scans the added lines for
secrets, runs the canonical validator on that exact tree, commits it with
compare-and-swap, and pushes. Other agents' uncommitted work stays untouched,
except that a named shared file (index.md, log.md, a manual) is committed whole,
including any concurrent lines it already holds.

`--pending` is the sweep used by the Claude Code Stop hook. It publishes every
pending vault change, from any agent, behind the same gates. Instead of blocking
the whole batch when something fails a gate, it holds back only the offending new
lines (for example an index entry linking to a page that does not exist yet) or
the offending files, and publishes the rest. Held-back content stays in the
working tree and goes out on a later sweep once it is consistent.

Exit codes: 0 pushed or nothing to publish; 1 usage or git error; 2 blocked by a
gate (nothing committed); 3 committed locally but the push failed.
"""

from __future__ import annotations

import argparse
import difflib
import json
import fcntl
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK_WAIT_SECONDS = 120

REFUSED_PREFIXES = ("raw/agent-contexts/",)
REFUSED_EXCEPTIONS = {"raw/agent-contexts/README.md"}
REFUSED_NAME = re.compile(r"(^|/)\.env(\..*)?$|\.(pem|key|p12|pfx)$", re.IGNORECASE)

SECRET_PATTERNS = [
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b")),
    ("slack-token", re.compile(r"\bxox[abposr]-[A-Za-z0-9-]{10,}")),
    ("anthropic-or-openai-key", re.compile(r"\bsk-(ant-)?[A-Za-z0-9_-]{20,}")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("stripe-key", re.compile(r"\b(sk|rk)_(live|test)_[A-Za-z0-9]{16,}")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("credentialed-url", re.compile(r"[a-z][a-z0-9+.-]*://[^/\s:@'\"`]+:[^/\s@'\"`]{3,}@", re.IGNORECASE)),
    (
        "secret-assignment",
        re.compile(
            r"(password|passwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret)"
            r"[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9/+_\-.]{12,}",
            re.IGNORECASE,
        ),
    ),
]
EMAIL = re.compile(r"\b([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
ALLOWED_EMAIL_LOCAL = re.compile(r"^(no-?reply|do-?not-?reply)$", re.IGNORECASE)
ALLOWED_EMAIL_DOMAIN = re.compile(
    r"(^|\.)(example\.(com|org|net)|users\.noreply\.github\.com|anthropic\.com)$|\.(test|invalid|example|localhost)$",
    re.IGNORECASE,
)


class GitError(RuntimeError):
    pass


def git(*args: str, env: dict | None = None, check: bool = True, input_text: str | None = None) -> str:
    full_env = dict(os.environ, GIT_LITERAL_PATHSPECS="1", **(env or {}))
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        env=full_env,
        input=input_text,
        capture_output=True,
        text=True,
        check=False,
    )
    if check and result.returncode != 0:
        raise GitError(f"git {' '.join(args[:3])}: {result.stderr.strip() or result.stdout.strip()}")
    return result.stdout


def normalize(raw_paths: list[str]) -> list[str]:
    tracked_in_head = set(git("ls-tree", "-r", "--name-only", "HEAD").splitlines())
    resolved: list[str] = []
    for raw in raw_paths:
        candidate = Path(raw) if os.path.isabs(raw) else ROOT / raw
        try:
            relative = candidate.resolve(strict=False).relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            raise GitError(f"outside the vault: {raw}") from None
        if candidate.is_dir():
            raise GitError(f"directories are not accepted; name each file: {relative}")
        if relative.startswith(".git/") or relative == ".git":
            raise GitError(f"refused: {relative}")
        if relative.startswith(REFUSED_PREFIXES) and relative not in REFUSED_EXCEPTIONS:
            raise GitError(f"refused: {relative} is local-only (agent handoff snapshots are never published)")
        if REFUSED_NAME.search(relative):
            raise GitError(f"refused: {relative} looks like a credential file")
        if not candidate.exists() and relative not in tracked_in_head:
            raise GitError(f"not found and not tracked: {relative}")
        if candidate.exists() and subprocess.run(
            ["git", "check-ignore", "-q", "--", relative], cwd=ROOT, check=False
        ).returncode == 0:
            raise GitError(f"refused: {relative} is gitignored")
        if relative not in resolved:
            resolved.append(relative)
    return resolved


def redact(value: str) -> str:
    return value if len(value) <= 8 else f"{value[:4]}…{value[-2:]}"


def scan(diff: str) -> list[str]:
    findings: list[str] = []
    current = "?"
    for line in diff.splitlines():
        if line.startswith("+++ "):
            current = line[6:] if line.startswith("+++ b/") else line[4:]
            continue
        if not line.startswith("+") or line.startswith("+++"):
            continue
        added = line[1:]
        for name, pattern in SECRET_PATTERNS:
            match = pattern.search(added)
            if match:
                findings.append(f"{current}: {name}: {redact(match.group(0))}")
        for match in EMAIL.finditer(added):
            local, domain = match.group(1), match.group(2)
            if not (ALLOWED_EMAIL_LOCAL.match(local) or ALLOWED_EMAIL_DOMAIN.search(domain)):
                findings.append(f"{current}: email-address: {redact(match.group(0))}")
    return findings


def validate_tree(index_env: dict) -> tuple[bool, str]:
    workdir = Path(tempfile.mkdtemp(prefix="vault-publish-"))
    try:
        git("checkout-index", "-a", f"--prefix={workdir}/", env=index_env)
        result = subprocess.run(
            [sys.executable, str(workdir / "scripts" / "validate_vault.py")],
            cwd=workdir,
            capture_output=True,
            text=True,
            check=False,
        )
        return result.returncode == 0, (result.stdout + result.stderr).strip()
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def acquire_lock(wait_seconds: float = LOCK_WAIT_SECONDS):
    lock_path = ROOT / git("rev-parse", "--git-path", "vault-publish.lock").strip()
    handle = open(lock_path, "w")
    deadline = time.monotonic() + wait_seconds
    while True:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return handle
        except BlockingIOError:
            if time.monotonic() > deadline:
                raise GitError("another publish held the lock for too long; retry") from None
            time.sleep(0.5)


def publish(paths: list[str], message: str, push: bool, dry_run: bool) -> int:
    branch = git("symbolic-ref", "--quiet", "--short", "HEAD", check=False).strip()
    if not branch:
        raise GitError("HEAD is detached; publish needs a branch")
    upstream = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}", check=False).strip()
    if push and not upstream:
        raise GitError(f"branch {branch} has no upstream to push to")

    relative = normalize(paths)
    lock = acquire_lock()
    index_fd, index_path = tempfile.mkstemp(prefix="vault-publish-index-")
    os.close(index_fd)
    index_env = {"GIT_INDEX_FILE": index_path}
    try:
        parent = git("rev-parse", "HEAD").strip()
        git("read-tree", parent, env=index_env)
        git("add", "-A", "--", *relative, env=index_env)
        changed = git("diff", "--cached", "--name-status", parent, env=index_env).strip()
        if not changed:
            print("PUBLISH=NOOP reason=no-changes-in-named-paths")
            return 0
        print(changed)

        findings = scan(git("diff", "--cached", "-U0", "--no-color", "--no-ext-diff", parent, env=index_env))
        if findings:
            print("\n".join(findings))
            print("PUBLISH=BLOCKED stage=secret-scan (remove or redact the values; never bypass)")
            return 2

        ok, output = validate_tree(index_env)
        if not ok:
            print("\n".join(output.splitlines()[-25:]))
            print("PUBLISH=BLOCKED stage=validation (the exact tree being committed fails the canonical validator)")
            return 2
        if dry_run:
            print("PUBLISH=DRY-RUN gates=pass")
            return 0

        code, _ = finish(index_env, parent, branch, upstream, message, relative, push)
        return code
    finally:
        os.unlink(index_path)
        lock.close()


def finish(index_env, parent, branch, upstream, message, synced_paths, push) -> tuple[int, str]:
    """Commit the private index with compare-and-swap, resync the shared index, and push."""
    tree = git("write-tree", env=index_env).strip()
    commit = git("commit-tree", tree, "-p", parent, "-F", "-", input_text=message).strip()
    git("update-ref", "-m", f"publish: {message.splitlines()[0]}", f"refs/heads/{branch}", commit, parent)
    short = commit[:7]
    synced = subprocess.run(
        ["git", "reset", "-q", commit, "--", *synced_paths],
        cwd=ROOT,
        env=dict(os.environ, GIT_LITERAL_PATHSPECS="1"),
        capture_output=True,
        text=True,
        check=False,
    )
    if synced.returncode != 0:
        print(f"warning: committed {short}, but the shared index was busy; run `git reset -q -- <paths>` later")
    if not push:
        print(f"PUBLISH=COMMITTED commit={short} push=skipped")
        return 0, short
    remote, remote_branch = upstream.split("/", 1)
    pushed = subprocess.run(
        ["git", "push", "--quiet", remote, f"{branch}:{remote_branch}"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if pushed.returncode != 0:
        print(pushed.stderr.strip())
        if "non-fast-forward" in pushed.stderr or "fetch first" in pushed.stderr:
            print(
                f"PUBLISH=COMMITTED commit={short} push=diverged (the remote has commits this checkout lacks; "
                "the user must decide how to integrate them, never force-push)"
            )
        else:
            print(f"PUBLISH=COMMITTED commit={short} push=failed (commit is local; the next publish pushes it)")
        return 3, short
    print(f"PUBLISH=PUSHED commit={short} branch={branch}")
    return 0, short


WIKILINK_ERROR = re.compile(r"broken wikilink \[\[(?P<link>.+)\]\] in (?P<file>.+)$")
TRAILING_PATH = re.compile(r": (?P<file>[^:]+)$")
MAX_SWEEP_ROUNDS = 40


def pending_paths() -> list[str]:
    entries = git("status", "--porcelain", "-z", "-uall").split("\0")
    paths: list[str] = []
    index = 0
    while index < len(entries):
        entry = entries[index]
        index += 1
        if len(entry) < 4:
            continue
        status, path = entry[:2], entry[3:]
        paths.append(path)
        if ("R" in status or "C" in status) and index < len(entries) and entries[index]:
            paths.append(entries[index])
            index += 1
    return sorted(set(paths))


def head_text(parent: str, relative: str) -> str:
    return git("show", f"{parent}:{relative}", check=False)


def without_link(head: str, content: str, token: str) -> str:
    """Revert only the new or changed lines that carry `token` back to their HEAD form."""
    old, new = head.split("\n"), content.split("\n")
    result: list[str] = []
    matcher = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal" or op == "delete":
            result.extend(new[j1:j2])
        elif op == "insert":
            result.extend(line for line in new[j1:j2] if token not in line)
        elif not any(token in line for line in new[j1:j2]):
            result.extend(new[j1:j2])
        elif i2 - i1 == j2 - j1:
            result.extend(old[i1 + k] if token in new[j1 + k] else new[j1 + k] for k in range(j2 - j1))
        else:
            result.extend(old[i1:i2])
    return "\n".join(result)


def stage(index_env: dict, parent: str, candidates: list[str], overrides: dict[str, str]) -> None:
    git("read-tree", parent, env=index_env)
    plain = [path for path in candidates if path not in overrides]
    if plain:
        git("add", "-A", "--", *plain, env=index_env)
    for path, content in overrides.items():
        if path not in candidates:
            continue
        sha = git("hash-object", "-w", "--stdin", input_text=content).strip()
        mode = "100755" if os.access(ROOT / path, os.X_OK) else "100644"
        git("update-index", "--add", "--cacheinfo", f"{mode},{sha},{path}", env=index_env)


def sweep(push: bool, dry_run: bool, hook: bool) -> dict:
    """Publish every consistent pending change; hold back only what fails a gate."""
    report: dict = {"published": [], "held": [], "commit": None, "status": "noop"}
    git_dir = ROOT / git("rev-parse", "--git-dir").strip()
    if any((git_dir / marker).exists() for marker in ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD")):
        report["status"] = "skipped-git-operation-in-progress"
        return report
    if not pending_paths():
        return report
    branch = git("symbolic-ref", "--quiet", "--short", "HEAD", check=False).strip()
    upstream = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}", check=False).strip()
    if not branch or (push and not upstream):
        report["status"] = "error: no branch or upstream"
        return report
    try:
        lock = acquire_lock(20 if hook else LOCK_WAIT_SECONDS)
    except GitError:
        report["status"] = "skipped-lock-busy"
        return report
    index_fd, index_path = tempfile.mkstemp(prefix="vault-sweep-index-")
    os.close(index_fd)
    index_env = {"GIT_INDEX_FILE": index_path}
    try:
        parent = git("rev-parse", "HEAD").strip()
        candidates: list[str] = []
        for path in pending_paths():
            try:
                candidates.extend(normalize([path]))
            except GitError as error:
                report["held"].append(f"{path}: {error}")
        overrides: dict[str, str] = {}
        for _ in range(MAX_SWEEP_ROUNDS):
            stage(index_env, parent, candidates, overrides)
            changed = git("diff", "--cached", "--name-only", parent, env=index_env).splitlines()
            if not changed:
                report["status"] = "noop" if not report["held"] else "held-only"
                return report
            findings = scan(git("diff", "--cached", "-U0", "--no-color", "--no-ext-diff", parent, env=index_env))
            if findings:
                for finding in findings:
                    path = finding.split(": ", 1)[0]
                    if path in candidates:
                        candidates.remove(path)
                        overrides.pop(path, None)
                        report["held"].append(f"{finding} (secret scan)")
                continue
            ok, output = validate_tree(index_env)
            if ok:
                break
            progress = False
            for raw_line in output.splitlines():
                line = raw_line.strip().lstrip("-").strip()
                link_error = WIKILINK_ERROR.search(line)
                if link_error:
                    path, token = link_error["file"].strip(), f"[[{link_error['link']}]]"
                    if path in candidates:
                        current = overrides.get(path, (ROOT / path).read_text(errors="replace"))
                        reduced = without_link(head_text(parent, path), current, token)
                        if reduced != current:
                            overrides[path] = reduced
                            report["held"].append(f"{path}: new line linking {token} (target not publishable yet)")
                            progress = True
                            continue
                        candidates.remove(path)
                        overrides.pop(path, None)
                        report["held"].append(f"{path}: {line}")
                        progress = True
                    continue
                trailing = TRAILING_PATH.search(line)
                if trailing and trailing["file"].strip() in candidates:
                    path = trailing["file"].strip()
                    candidates.remove(path)
                    overrides.pop(path, None)
                    report["held"].append(f"{path}: {line}")
                    progress = True
            if not progress:
                report["status"] = "blocked: " + "; ".join(output.splitlines()[-5:])
                return report
        else:
            report["status"] = "blocked: too many hold-back rounds"
            return report
        report["published"] = changed
        if dry_run:
            report["status"] = "dry-run"
            return report
        shown = "\n".join(f"- {path}" for path in changed[:20])
        more = f"\n- ... and {len(changed) - 20} more" if len(changed) > 20 else ""
        message = (
            f"vault: publish {len(changed)} pending change(s)\n\n"
            "Automatic sweep (publish --pending) after the secret-scan and validation gates passed.\n\n"
            f"{shown}{more}\n"
        )
        code, short = finish(index_env, parent, branch, upstream, message, changed, push)
        report["commit"] = short
        report["status"] = {0: "pushed", 3: "committed-not-pushed"}.get(code, "error")
        return report
    finally:
        os.unlink(index_path)
        lock.close()


def hook_main() -> int:
    """Claude Code Stop hook: sweep silently; speak only when something was published or held back."""
    try:
        import contextlib
        import io

        with contextlib.redirect_stdout(io.StringIO()):
            report = sweep(push=True, dry_run=False, hook=True)
    except Exception as error:  # a hook must never break the session
        print(json.dumps({"systemMessage": f"Vault auto-publish failed: {error}"}))
        return 0
    parts = []
    if report["status"] == "pushed":
        parts.append(f"Vault: pushed {len(report['published'])} file(s) to GitHub ({report['commit']}).")
    elif report["status"] == "committed-not-pushed":
        parts.append(f"Vault: committed {report['commit']} but the push failed; the next sweep retries.")
    elif report["status"].startswith(("blocked", "error")):
        parts.append(f"Vault auto-publish {report['status']}")
    if report["held"]:
        held = "; ".join(report["held"][:4]) + (f"; +{len(report['held']) - 4} more" if len(report["held"]) > 4 else "")
        parts.append(f"Held back until consistent: {held}")
    if parts:
        print(json.dumps({"systemMessage": " ".join(parts)}))
    return 0


def quiet_sweep(push: bool) -> int:
    """launchd sweeper: stay silent when idle; log one timestamped line when the outcome changes."""
    import contextlib
    import io

    stamp = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            report = sweep(push=push, dry_run=False, hook=True)
    except Exception as error:
        print(f"{stamp} SWEEP=error {error}", flush=True)
        return 1
    status = report["status"]
    if status in ("noop", "skipped-lock-busy", "skipped-git-operation-in-progress"):
        return 0
    held = "; ".join(report["held"])
    summary = f"SWEEP={status} commit={report['commit']} files={len(report['published'])}" + (f" held: {held}" if held else "")
    state = ROOT / git("rev-parse", "--git-path", "vault-sweeper.last").strip()
    if status == "held-only" and state.exists() and state.read_text() == summary:
        return 0
    state.write_text(summary)
    print(f"{stamp} {summary}", flush=True)
    return 0 if status in ("pushed", "held-only") else 2


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    if len(sys.argv) > 1 and sys.argv[1] == "--hook":
        return hook_main()
    parser.add_argument("-m", "--message", action="append", help="commit message; repeat for paragraphs")
    parser.add_argument("--no-push", action="store_true", help="commit locally without pushing")
    parser.add_argument("--dry-run", action="store_true", help="run the gates without committing")
    parser.add_argument("--pending", action="store_true", help="sweep: publish every pending change, holding back only what fails a gate")
    parser.add_argument("--quiet", action="store_true", help="with --pending: background mode for the launchd sweeper; log one timestamped line only when something changes")
    parser.add_argument("paths", nargs="*", help="vault-root-relative or absolute file paths you created, edited, or deleted")
    args = parser.parse_args()
    if args.pending and args.quiet:
        return quiet_sweep(push=not args.no_push)
    if args.pending:
        try:
            report = sweep(push=not args.no_push, dry_run=args.dry_run, hook=False)
        except GitError as error:
            print(f"PUBLISH=ERROR {error}")
            return 1
        for path in report["published"]:
            print(f"published: {path}")
        for item in report["held"]:
            print(f"held: {item}")
        print(f"SWEEP={report['status']} commit={report['commit']}")
        return 0 if report["status"] in ("pushed", "noop", "dry-run", "held-only") else 2
    if not args.message or not args.paths:
        parser.error("-m and at least one path are required (or use --pending)")
    message = "\n\n".join(part.strip() for part in args.message) + "\n"
    try:
        return publish(args.paths, message, push=not args.no_push, dry_run=args.dry_run)
    except GitError as error:
        print(f"PUBLISH=ERROR {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
