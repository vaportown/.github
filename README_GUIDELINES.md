# README guidelines

A `vaportown` repository README is the public front door and technical contract for the project. Within two minutes, a new developer should know what it does, run one task to visible output, understand its boundaries, and locate formal verification and docs.

These guidelines define a seven-step trust path rather than a rigid boilerplate template. Scale section depth to the size of the repository while preserving the order of reader decisions. Apply [`DOCUMENTATION_GUIDELINES.md`](DOCUMENTATION_GUIDELINES.md) across `docs/`, and apply [`STYLE.md`](STYLE.md) and [`WRITING.md`](WRITING.md) to every sentence.

## Follow the seven-step trust path

Order every repository README around the sequence of questions a skeptical builder asks:

1. **What is this? (H1 + `<= 220` char lead).** State the canonical name (`names.name`), what a developer does with it, and its platform or license scope.
2. **Why does it exist? (3 to 4 concrete capabilities):** Pair each user-visible benefit with the developer-English mechanism that makes it work and its nearest boundary.
3. **Quickstart (`<= 3` commands to first visible output):** Give the shortest supported install command followed immediately by one runnable task and its representative output.
4. **How it behaves (everyday workflow):** Show the core commands, configuration, or native UI interactions with observable verbs and stable nouns.
5. **Boundaries and limits:** State OS requirements, Keychain and local-data scope, network behavior, and when another tool is a better choice, once and positively.
6. **`## Verification & architecture`:** Present system structure and proofs: architecture diagrams, `TLA+` specs, `Lean 4` theorems, deterministic simulation suites, denominated benchmarks, and runnable test commands.
7. **Documentation map:** Route readers by task to tutorials, how-to guides, reference tables, and deep-dive explanations.

A focused library or plugin may compress Steps 4 through 7 into compact sections, whereas a daemon, browser, or macOS app needs all seven.

## Keep backstage proof identifiers out of the opening

Agent-authored systems READMEs often dump formal-proof names, wire-protocol codes, and governance jargon into the first screen before explaining what the software does.

- **Step down the three-altitude ladder.** Follow [progressive disclosure](STYLE.md#step-down-the-three-altitude-ladder): open on the felt workflow problem and benefit before naming implementation nouns, structs, or localhost ports.
- **Strict front-door rule.** Keep `TLA+` or `Lean 4` invariants (`NoStaleOriginalStop`), DST counts, escape codes (`OSC 7501`), diff tags (`(v0.2)`), and [governance words](STYLE.md#write-for-the-reader-not-the-build) out of openings.
- **Hold the precision floor:** Translate mechanisms into exact developer English, never casual filler. Write *"Vapor confirms a rate-limited session has exited before starting your backup harness"*, not `NoStaleOriginalStop` on line 1 and not *"Vapor waits and switches"*.
- **Put formal receipts in Step 6 (`## Verification & architecture`).** Once engineers know the user job, show the `TLA+` link, `vapor-sim` command, and `p99` benchmark. Define each invariant in one sentence beside its identifier and link directly to `specs/` or `tests/`.

## Open with the durable product (`<= 220` characters)

- Use a single `# <Product Name>` H1 matching canonical Vapor naming (`Vapor`, `Vapor Browser`, `Vapor Forum`, `Vapor Music`, `Cumulus`, `vapor-spec`, `vlint`).
- Write a one- or two-sentence lead (`<= 220` characters) aligned with the registry's `medium` field ([`MESSAGING.md`](MESSAGING.md)). Sentence 1 names the product and user job; Sentence 2 states the core mechanism or platform scope (`macOS 14+, Apple silicon, FSL-1.1-MIT`).
- **Put benefit before implementation noun** in README leads and sibling-suite tables. Introduce sibling tools (`Rex`, `Vapor Browser`, `Cumulus`, `vlint`) by job on first mention, and explain background services (`vapord`) by role before naming ports.
- Keep GitHub About text, package manifests (`package.json`, `Cargo.toml`), Homebrew `desc`, CLI bare output, and website metadata factually aligned with this opening.

## Make "Why" bullets earn their space

- Write three or four concise items. Lead each capability bullet with the user benefit before naming the implementation mechanism (*"Switch rate-limited sessions across accounts without losing context"*, then name `vapord`).
- Apply the **Swap Test** and **Number-for-Adjective** rule from [`STYLE.md`](STYLE.md#support-each-claim): replace hype adjectives with exact behaviors, latencies, or failure guarantees.
- Never end every bullet with a defensive non-claim ("does not replace X"). Put broad scope exclusions once in `## Limits`.

## Reach first value in three commands or fewer

Installation by itself is not first value. Show one finished task immediately after install:

- **Zero branching in the quickstart.** Pick the primary install route, run one command, and show the output in a separate `text` block. Link alternative OS or build setups below.
- **Copy-buffer hygiene:** Strip `$ ` and `% ` prompts and never mix stdout into copyable `bash` blocks ([`DOCUMENTATION_GUIDELINES.md`](DOCUMENTATION_GUIDELINES.md#enforce-copy-buffer-hygiene)).
- **Canonical `vaportown/*` URLs.** Point every `git clone`, `brew install`, tarball URL, badge, and doc link to `vaportown/*` and `vapor.town`, derived from the current release version.
- **Name side effects beside the command** when a quickstart step starts a background daemon (`vapord`), binds loopback (`127.0.0.1:7845`, `127.0.0.1:7846`), or prompts for macOS Keychain permissions.

## Show everyday behavior and scope boundaries

- Demonstrate the three to five commands or UI actions that cover 80% of daily work, leaving exhaustive flag matrices to `docs/reference.md` or `--help`.
- Dedicate a brief `## Limits` (or `## Security and limits`) section to material constraints:
  - OS and architecture requirements (`macOS 14+ on Apple silicon`);
  - credential storage and network boundaries (what stays on disk or in Keychain vs what reaches provider APIs);
  - known platform ceilings stated directly (such as macOS `WKWebView` rejecting hardware WebAuthn security keys via `NotAllowedError` when no OTP fallback exists);
  - when a simpler or different tool is the better fit.

## Present verification and benchmarks with Tufte rigor

Under `## Verification & architecture`:

- Provide a concise component overview (one compact Mermaid/SVG diagram or a short responsibility table) naming binaries, endpoints, and data stores.
- List runnable verification commands (`cargo test --workspace`, `cargo test -p vapor-sim`, `swift test`, `bun run verify`) so contributors can reproduce checks locally.
- When citing `TLA+` (`specs/InPlaceRotation.tla`), `Lean 4`, or simulations, link the spec file and state what property it checks in one sentence. State what remains outside the model, such as OS kernel scheduling or remote provider API changes.
- Follow Tufte's denominator rules in [`STYLE.md`](STYLE.md#present-data-and-visuals-with-tufte-integrity): state `p50`/`p99`, sample count `n`, hardware/OS, and exclusions, separating CI budgets from observed runs.

## Adapt depth to the repository shape

| Repository shape | Front-door focus (Steps 1 to 3) | Retained body (Steps 4 to 6) | Linked `docs/` depth (Step 7) |
| --- | --- | --- | --- |
| Daemon + CLI (`vapor`) | Identity, multi-account routing outcome, `<= 3`-command session run | Core CLI verbs, credential & process boundaries, `TLA+`/DST verification | Full verb/flag reference, wire protocol (`OSC 7501`), contributor runbooks |
| Native macOS app (`vapor-mac`, `vapor-browser`, `vapor-music`) | Identity, native workflow + restrained screenshot or CLI loop, install | Rex UI / CLI parity, macOS permissions & Keychain scope, 120 Hz & architecture proof | Profile/automation recipes, Sparkle release verification, full CLI reference |
| Library, diagram kit, or plugin (`vapor-diagrams`, `vapor-plugin-claude-reset`) | Identity, install, smallest working snippet + output | Public API contract, compatibility, verification tests | Exhaustive option catalogs, schema specs, integration recipes |
| Developer tool (`Cumulus`, `vapor-spec`, `vlint`) | Show a failing example and the command that locates it | Explain the result, the fix, and how to rerun the check | Input formats, exit codes, CI examples |
| Web / service repo (`vaportown`, `vapor-forum`) | Identity, local dev or live URL, one end-to-end check | Route/data model, auth & storage boundaries, verification gates | Deployment runbooks, moderation/editorial schemas |

## Keep READMEs and `vapor.town` aligned

Choose one explicit synchronization pattern per product:

1. **Render full or marked README sections** at build time for technical libraries and CLI plugins, validating marker integrity and link resolution in tests.
2. **Maintain a dedicated `vapor.town` product route** for flagship apps (`Vapor`, `Vapor Browser`). Share one source record for canonical name, version, install command, repository URL, OS floor, and license, testing parity across the site, README, and `/llms.txt`.

## Quiet layout and pre-merge checklist

Before opening or merging a README pull request, verify every item:

- [ ] H1 uses the canonical product name. The lead (`<= 220` chars) states what the reader gets without praise, diff words (*now, still, v0.2*), or internal proof tokens.
- [ ] Zero authored em dashes (U+2014), zero exclamation marks, sentence case on all headings, and Oxford commas throughout.
- [ ] Quickstart reaches visible output in `<= 3` copyable commands with zero `$ ` prompts, zero interleaved stdout, and zero OS branching.
- [ ] Every GitHub URL points to `vaportown/*` (zero stale `hraness/*` links), and every table/heading renders in GitHub Flavored Markdown.
- [ ] Formal invariants (`TLA+`, `Lean 4`, DST seeds) sit under `## Verification & architecture` with working file links, and benchmarks state `p50`/`p99`, `n`, hardware, and exclusions.
- [ ] Prose reads naturally aloud at speaking pace with average sentences of 14 to 18 words (`<= 28` words max).

## Attribution

This seven-step trust architecture builds on the executable-reality README structure pioneered in [Agencity](https://github.com/kousun12/agencity/tree/4beeb6fef202a491959ceef9b1f74d1567349b4c), extended with Diátaxis routing ([`DOCUMENTATION_GUIDELINES.md`](DOCUMENTATION_GUIDELINES.md)) and Tufte analytical evidence standards ([`STYLE.md`](STYLE.md)).
