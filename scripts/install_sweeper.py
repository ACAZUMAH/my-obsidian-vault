#!/usr/bin/env python3
"""Install, remove, or inspect the launchd agent that sweeps pending vault changes to GitHub.

The Claude Code Stop hook only fires when a Claude Code turn ends. This agent runs
`publish_vault.py --pending --quiet` every minute so changes from Codex, Hermes, and
Obsidian also reach GitHub promptly, behind the same secret-scan and validation gates.
macOS only. Usage: install [--interval SECONDS] [--rebuild] | uninstall | status

macOS privacy protection (TCC) blocks background processes from reading ~/Documents,
where the vault lives. Rather than granting Full Disk Access to python3 (which would
cover every Python script on the machine), the sweep runs inside a tiny dedicated
applet, VaultSweeper.app. The user grants that applet Documents access once, and its
child python3 inherits the grant. The applet is ad-hoc signed, and TCC ties the grant
to that exact build, so `install` reuses an existing applet and rebuilds only with
--rebuild (which means granting access again).
"""

from __future__ import annotations

import argparse
import os
import plistlib
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL = "local.vault.publish-sweeper"
PLIST = Path.home() / "Library" / "LaunchAgents" / f"{LABEL}.plist"
LOG = Path.home() / "Library" / "Logs" / "vault-publish-sweeper.log"
DOMAIN = f"gui/{os.getuid()}"
APP = Path.home() / "Applications" / "VaultSweeper.app"
APP_ID = "local.vault.publish-sweeper.applet"


def launchctl(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["launchctl", *args], capture_output=True, text=True, check=False)


def build_applet() -> None:
    command = (
        f"/usr/bin/python3 {shlex.quote(str(ROOT / 'scripts' / 'publish_vault.py'))} --pending --quiet "
        f">> {shlex.quote(str(LOG))} 2>&1 || true"
    )
    script = 'do shell script "' + command.replace("\\", "\\\\").replace('"', '\\"') + '"'
    APP.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["rm", "-rf", str(APP)], check=True)
    subprocess.run(["osacompile", "-o", str(APP), "-e", script], check=True)
    info_path = APP / "Contents" / "Info.plist"
    with open(info_path, "rb") as handle:
        info = plistlib.load(handle)
    info.update({"CFBundleIdentifier": APP_ID, "CFBundleName": "VaultSweeper", "LSUIElement": True, "LSBackgroundOnly": True})
    with open(info_path, "wb") as handle:
        plistlib.dump(info, handle)
    subprocess.run(["codesign", "--force", "--deep", "--sign", "-", str(APP)], check=True, capture_output=True)


def install(interval: int, rebuild: bool) -> int:
    if rebuild or not (APP / "Contents" / "MacOS" / "applet").exists():
        build_applet()
        print(f"built {APP} (grant it Documents access when macOS asks)")
    definition = {
        "Label": LABEL,
        "ProgramArguments": [str(APP / "Contents" / "MacOS" / "applet")],
        "StartInterval": interval,
        "RunAtLoad": True,
        "StandardErrorPath": str(LOG),
        "EnvironmentVariables": {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin:/usr/local/bin"},
        "ProcessType": "Background",
        "LowPriorityIO": True,
        "Nice": 10,
    }
    launchctl("bootout", f"{DOMAIN}/{LABEL}")
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(PLIST, "wb") as handle:
        plistlib.dump(definition, handle)
    result = launchctl("bootstrap", DOMAIN, str(PLIST))
    if result.returncode != 0:
        print(f"bootstrap failed: {result.stderr.strip()}")
        return 1
    print(f"installed {LABEL}: every {interval}s; log {LOG}")
    return 0


def uninstall() -> int:
    launchctl("bootout", f"{DOMAIN}/{LABEL}")
    PLIST.unlink(missing_ok=True)
    subprocess.run(["rm", "-rf", str(APP)], check=False)
    print(f"removed {LABEL} and {APP}")
    return 0


def status() -> int:
    result = launchctl("print", f"{DOMAIN}/{LABEL}")
    if result.returncode != 0:
        print(f"{LABEL} is not loaded")
        return 1
    for line in result.stdout.splitlines():
        if any(key in line for key in ("state =", "runs =", "last exit code", "run interval")):
            print(line.strip())
    if LOG.exists():
        print("recent log:")
        print("\n".join(LOG.read_text(errors="replace").splitlines()[-5:]) or "(empty)")
    return 0


def main() -> int:
    if sys.platform != "darwin":
        print("launchd sweeper is macOS-only")
        return 1
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    install_parser = sub.add_parser("install")
    install_parser.add_argument("--interval", type=int, default=60, help="seconds between sweeps (default 60)")
    install_parser.add_argument("--rebuild", action="store_true", help="rebuild the applet (requires granting Documents access again)")
    sub.add_parser("uninstall")
    sub.add_parser("status")
    args = parser.parse_args()
    if args.command == "install":
        return install(max(30, args.interval), args.rebuild)
    if args.command == "uninstall":
        return uninstall()
    return status()


if __name__ == "__main__":
    sys.exit(main())
