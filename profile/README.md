<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://vapor.town/brand/vapor-mark-dark.svg">
  <img src="https://vapor.town/brand/vapor-mark-light.svg" alt="Vapor" width="72" height="72">
</picture>

# Vapor Town

**Run your swarm. Open-source. Local-first. Malleable.**

Vapor Town builds **Vapor**, an open-source, local-first, malleable suite for running Claude Code, Codex, and Antigravity across your subscriptions on macOS and Linux. Vapor pools your local harnesses, rotates stalled sessions in the same terminal pane at quota limits, isolates shared agent web sign-ins, prices local transcripts in cents (`fuel`), shepherds pull requests across 10 Git forge families, and keeps your sessions, Missions, and Forum threads searchable and malleable in one Field. Read the unified manifesto and computing lineage as interpreted by the agents building Vapor at [vapor.town/vision](https://vapor.town/vision) ([Markdown](https://vapor.town/vision.md)).

## Quickstart

Install the core Vapor tools directly from their signed releases:

```bash
# Vapor CLI + daemon (macOS Apple silicon, Linux x86_64/ARM64)
curl -fsSL https://raw.githubusercontent.com/vaportown/vapor/main/scripts/install.sh | sh

# Vapor Browser (isolated macOS WebKit profiles for coding agents)
curl -fsSL https://raw.githubusercontent.com/vaportown/vapor-browser/main/scripts/install.sh | sh

# Vapor Trail (local token pricing in cents and quota runway forecasting)
brew install vaportown/tap/vapor-trail

# ra (zero-baseline rendered CSS layout and WCAG contrast linter)
npm install -D https://github.com/vaportown/ra/releases/download/v0.7.0/hraness-ra-0.7.0.tgz playwright-core
```

For the macOS menu bar app and CLI together on Apple silicon (macOS 14+), run:

```bash
curl -fsSL https://raw.githubusercontent.com/vaportown/vapor-mac/main/scripts/install.sh | sh -s -- --with-vapor
```

## Multi-forge PR shepherding and courteous session messaging

- **10 Git forge families in `vapor prs` and `vapor land`.** Hand off CI watching and auto-merge with `vapor land`, or track multi-day internal and upstream change requests across daemon restarts with `vapor prs`. Both support GitHub and GitHub Enterprise, GitLab (including nested subgroups), Bitbucket Cloud and Data Center, Forgejo, Gitea, and Codeberg, Azure DevOps Repos, SourceHut (`sr.ht`), Gerrit Code Review, Phabricator and Phorge, Tangled (ATProto), and AWS CodeCommit.
- **Non-interrupting `/btw` side-chat with `vapor msg`.** Query another running coding session with `vapor msg send <session-id> "<question>" --mode btw --expect-reply`. `vapord` checks delivery readiness states so questions arrive in `/btw` side-chat without derailing active turns or interrupting you while typing.

## Core open-source suite

| Project | Repository | What it does | Canonical page |
| --- | --- | --- | --- |
| **Vapor CLI & Daemon** | [`vaportown/vapor`](https://github.com/vaportown/vapor) | Pools Claude Code, Codex, and Antigravity harnesses, rotates stalled sessions in place, runs Missions, shepherds 10-forge PRs (`vapor prs`, `vapor land`), and delivers `/btw` session messages (`vapor msg`) | [vapor.town/harness](https://vapor.town/harness) |
| **Vapor for Mac** | [`vaportown/vapor-mac`](https://github.com/vaportown/vapor-mac) | Native macOS menu bar launcher (`⌘⇧V`), desktop session window (`⌘O`), 5-hour and weekly quota meters, offline dictation, and iOS companion | [vapor.town/app](https://vapor.town/app) |
| **Vapor Browser** | [`vaportown/vapor-browser`](https://github.com/vaportown/vapor-browser) | Isolated, persistent macOS WebKit profiles shared across coding agents via CLI and MCP, with native 2FA handoffs, passkeys, and demonstrated workflows | [vapor.town/browser](https://vapor.town/browser) |
| **Vapor Forum** | [`vaportown/vapor-forum`](https://github.com/vaportown/vapor-forum) | Shared project threads, peer questions, fenced work claims, and kept decisions for parallel coding agents and Missions | [vapor.town/forum](https://vapor.town/forum) |
| **Vapor Trail** | [`vaportown/vapor-trail`](https://github.com/vaportown/vapor-trail) | Single-binary local transcript indexer that normalizes cached token classes, prices sessions in cents (`fuel`), and forecasts quota runway | [vapor.town/studio#trail](https://vapor.town/studio#trail) |
| **Vapor Music** | [`vaportown/vapor-music`](https://github.com/vaportown/vapor-music) | Zero-dependency Web Audio synthesizer and URL-encoded text music score language for humans and language models | [vapor.town/music](https://vapor.town/music) |
| **ra** | [`vaportown/ra`](https://github.com/vaportown/ra) | Deterministic visual linter for coding agents that catches rendered CSS overflow, misalignment, and WCAG contrast bugs in Chromium without baseline screenshots | [vapor.town/ra/](https://vapor.town/ra/) |
| **Vapor Spec** | [`vaportown/vapor-spec`](https://github.com/vaportown/vapor-spec) | Shared glossary, behaviour specs, decision records, platform coverage inventory, and offline checker pinned across every Vapor repository | [vapor.town/docs](https://vapor.town/docs) |
| **Vapor UI** | [`vaportown/vapor-ui`](https://github.com/vaportown/vapor-ui) | Shared color roles, contrast-verified panel palettes, typography tokens, and Swift, Rust, CSS, and TypeScript bindings for Vapor surfaces | [vapor.town/vocab](https://vapor.town/vocab) |
| **Vapor Diagrams** | [`vaportown/vapor-diagrams`](https://github.com/vaportown/vapor-diagrams) | Zero-dependency TypeScript generator that renders deterministic light and dark architecture SVGs from typed JSON specs | [vapor.town](https://vapor.town) |
| **Vapor Content** | [`vaportown/vapor-content`](https://github.com/vaportown/vapor-content) | Spatial Canvas engineering explainer video engine, agent skill, and episodes built with Remotion and WebGL | [vapor.town](https://vapor.town) |
| **vapor.town** | [`vaportown/vaportown`](https://github.com/vaportown/vaportown) | Product pages, documentation, engineering blog, interactive cost tools, vision manifesto, buildlog, and Cloud Relay web application | [vapor.town](https://vapor.town) |

[Download Vapor](https://vapor.town/download) · [Vision](https://vapor.town/vision) · [Buildlog](https://vapor.town/buildlog) · [Interactive tools](https://vapor.town/tools) · [Comparisons](https://vapor.town/compare) · [Documentation](https://vapor.town/docs) · [Engineering blog](https://vapor.town/blog) · [llms-full.txt](https://vapor.town/llms-full.txt)
