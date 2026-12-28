# Contributing to Vapor and Hraness repositories

Start with the repository that owns the product, daemon, native app, or documentation you want to change. Follow its local setup, test suite, and required CI checks; a repository's own `CONTRIBUTING.md` takes precedence over this organization default.

## Report an issue or propose a change

These guidelines apply to `vapor`, `vapor-browser`, `vapor-grid`, `vapor-mac`, `vapor-trail`, `vaportown`, `tunebuild`, `voxel`, `npc-sdk`, and `aicharts`.

Search open and closed issues and pull requests first. If someone reported the same problem, add your result there. For example, if a shortcut fails only in a narrow terminal, include the widths where it works and where it fails. Link a separate report when the steps reveal a different failure.

- **Bug reports.** Give the version, platform, shortest steps you tried, expected result, and observed result. Use invented sample data. Leave out private logs, credentials, and personal details.
- **Feature requests.** Describe what you want to do, what gets in the way, and where your workaround falls short. Discuss the tradeoff before building a new feature.
- **Pull requests.** Explain one change and link any related work. For a fix, show a case that fails before the change and passes afterward. Include a nearby case that should keep working. Say what you tested and what you couldn't verify.

If you use an AI tool, review the draft yourself, verify its claims, and be ready to answer follow-up questions. Keep agents from filing unreviewed issues or pull requests.

Reviewers may compare earlier contributions in the same repository to see what others have tried. Each change needs its own evidence, including your first contribution and any follow-up fixes.

## Set up your development tools

When configuring Claude Code, Codex, Antigravity, or Devin on a development machine, [register the shared browser policy](BROWSER_AUTOMATION.md#register-the-rule-with-agents) in global instructions. Keep the canonical `browser-automation` block first in every repository's root `AGENTS.md` (with `@AGENTS.md` in `CLAUDE.md`) via `scripts/register-browser-policy.py --repo`.

Before drafting or editing any prose, README, documentation page, CLI help screen, native UI string, or blog post, read and follow [`vaportown/.github`](https://github.com/vaportown/.github):

- [`WRITING.md`](https://github.com/vaportown/.github/blob/main/WRITING.md) for spoken cadence, active verbs, and the technical precision floor (exact developer English rather than governance jargon or folksy vagueness).
- [`STYLE.md`](https://github.com/vaportown/.github/blob/main/STYLE.md) for public prose, canonical Vapor names, Stripe-grade budgets, Tufte visual integrity, sentence case, Oxford commas, and zero em dashes (U+2014) or exclamation marks.
- [`DOCUMENTATION_GUIDELINES.md`](https://github.com/vaportown/.github/blob/main/DOCUMENTATION_GUIDELINES.md) for Diátaxis four-quadrant separation, copy-buffer hygiene, and HTML / `.md` / `/llms.txt` parity.
- [`README_GUIDELINES.md`](https://github.com/vaportown/.github/blob/main/README_GUIDELINES.md) for the seven-step repository trust path, placing formal `TLA+`, `Lean 4`, and DST identifiers under `## Verification & architecture` rather than in opening paragraphs.
- [`CLI_MENU_STYLE.md`](https://github.com/vaportown/.github/blob/main/CLI_MENU_STYLE.md) for CLI budgets, two-line `✗ / →` errors, JSON envelopes, and Rex-native macOS menu bar and window microcopy.
- [`ENGINEERING_ESSAYS.md`](https://github.com/vaportown/.github/blob/main/ENGINEERING_ESSAYS.md) and [`ARTICLE_COPY.md`](https://github.com/vaportown/.github/blob/main/ARTICLE_COPY.md) for scar-first technical essays, product introductions, and provenance records.

For setup instructions, follow the [agent prompt guidance](DOCUMENTATION_GUIDELINES.md#offer-a-copyable-agent-prompt) and [share the README example with the site](README_GUIDELINES.md#keep-readmes-and-vaportown-aligned).

For optional product updates and development support, follow [`SUPPORT_INVITATIONS.md`](SUPPORT_INVITATIONS.md) so signup and payment always remain under explicit user control.
