# AGENTS.md — flext-tap-ldap

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_tap_ldap` · deps: `flext-cli`, `flext-core`, `flext-ldap`,
`flext-meltano`

## Overview

Singer **tap** (extractor) for LDAP directory services. Thin driver over `flext-meltano`
(ADR-006), delegating extraction to `flext-ldap`.

## Structure

```text
src/flext_tap_ldap/
├── api.py            # FlextTapLdapService — builds a declarative meltano.Tap (TapSpec)
├── base.py cli.py    # imports the meltano service layer
├── services/         # FlextTapLdapExtractService (extraction)
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
└── _models/ _utilities/
```

## Code Map

| Symbol                       | Kind  | Location    | Role                                        |
| ---------------------------- | ----- | ----------- | ------------------------------------------- |
| `FlextTapLdapService`        | class | `api.py`    | declarative `meltano.Tap`; builds `TapSpec` |
| `FlextTapLdapExtractService` | class | `services/` | LDAP extraction (delegates to `flext-ldap`) |

Extends the `flext-meltano` tap base; Singer SDK plumbing is owned by the meltano
facade.

## Anti-Patterns / Gotchas

- **`tap.py.bak` / `streams.py.bak` / `client.py.bak` are dead artifacts** — not active
  entrypoints, do not treat them as source.
- Acceptance = the tap's public CLI works end-to-end (Singer stream output).

## Conventions (specific to this package)

- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

```bash
make check
make test # tests/{unit,e2e}
```
