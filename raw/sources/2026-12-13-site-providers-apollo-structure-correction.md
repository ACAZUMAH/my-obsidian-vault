# Providers and the Apollo client have their own folders; follow the manual's architecture

Date: 2026-12-13
Source: the user's own words in a Claude Code session on the Foundry workspace, relayed by the main agent (expletives omitted, marked […]), plus the agent's same-day check of the reference projects. No secret is recorded here.

## User's words (verbatim, expletives omitted)

> there is supposed to be a folder called providers for mantine provider, theme provider and org provider so why […] am I seeing something else??. oh my God I connected you a my vault made sure you have access to all my projects and still if I ask you to do somethings you still give me […] stupid code structure […]. there should […] also be apollo folder the configure the apollo client and you […] sent it to helpers, […]. the […] vault software operating manual should have everything on how I structure code and architecture so why the hell am I reviewing the code to find out that you don't […] follow my architecture but does things how you see fit

## Context

For Foundry slice 3 the agent connected the Imperium website (`imperium-vault-gaurd`) to Foundry-Backend's public organization profile with a hand-written `fetch` GraphQL client in `src/helpers/api.ts`, a provider in `src/app/OrganizationProfileProvider.tsx`, its context and reader hooks in `src/helpers/organizationProfileContext.tsx`, hand-typed schema interfaces, and `MantineProvider` set up inline in `App.tsx` and again in the SSR package. It did not read the manual's frontend runtime rules or map the reference repos first, although the manual already required it (a new frontend piece follows the user's structure; map the newest reference repos before writing code).

## Reference check (2026-12-13)

- Foundry tenants and admin portals: `src/providers/MantineThemeProvider.tsx`; `src/providers/system/` with `SystemProvider.tsx`, `hooks/`, `helpers/`, `index.ts`; GraphQL Codegen (`codegen.ts`) writing `src/interfaces/graphql/graphql.ts`; query hooks with private gql, typed `useQuery<Pick<Query, ...>>`, named data, display flags, then `...result` (`src/organization/organizationOverview/hooks/useOrganizationQuery.ts`); `VITE_API_BASE_URL` is the backend origin and the client posts to `/graphql` on it.
- LivelyCura CheckCity app (an organization's own app, like the website): `src/apollo/client.ts` builds the Apollo client and sends `client: CLIENT_NAME`; `src/apollo/index.tsx` wraps `ApolloProvider`; `src/customApp/` loads the app's organization with a query hook, provides it through a context, and components read it with a reader hook; `App.tsx` stacks the named providers.

## Rule (as applied)

A frontend app's runtime layer follows the user's structure whenever a piece is added, not only when a project starts: the Apollo client is configured in `src/apollo` (client and provider), providers live in `src/providers` (the Mantine theme provider, and one folder per data provider with its hooks, helpers, interfaces and index), schema types come from GraphQL Codegen, and query hooks follow the manual's hook contract. No hand-written fetch GraphQL client in `src/helpers`, and no provider in `src/app`. Read the manual's frontend section and map the reference repos before writing the code, and give every build or review agent that standard.
