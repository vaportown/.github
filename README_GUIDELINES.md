# README guidelines

A developer opening a Vapor repository should be able to decide whether the tool fits, try it, and recognize success. Give them a manual path and a prompt they can paste into a coding agent. Both paths should lead to the same result.

Use the [documentation guidelines](DOCUMENTATION_GUIDELINES.md) for setup, navigation, and references. Follow [STYLE.md](STYLE.md) and [WRITING.md](WRITING.md) for voice and terminology.

## Follow the seven-step trust path

1. Name the product and the outcome. Describe one problem a developer can recognize.
2. Show what the product does with that problem. Name the input, the result, and what the user decides.
3. Put prerequisites, installation, a first run, and representative output together. Include [Ask your agent](DOCUMENTATION_GUIDELINES.md#offer-a-copyable-agent-prompt) beside the manual steps.
4. Explain when to use it. Compare the same operation by hand, with a built-in feature, and with the closest alternative. Give each a reason to choose it.
5. Change one input and show how the result changes. Explain the relevant limits, side effects, and recovery path.
6. Put architecture, tests, and the claims they verify under `## Verification & architecture`.
7. Link to deeper material where readers need it. Keep setup and the first working example on the page.

Scale each part to the project. A short command and its output can do more than a feature list.

## Keep backstage proof identifiers out of the opening

Agent-authored systems READMEs often dump formal-proof names, wire-protocol codes, and governance jargon into the first screen before explaining what the software does.

- **Step down the three-altitude ladder.** Follow [progressive disclosure](STYLE.md#step-down-the-three-altitude-ladder): open on the felt workflow problem and benefit before naming implementation nouns, structs, or localhost ports.
- **Strict front-door rule.** Keep `TLA+` or `Lean 4` invariants (`NoStaleOriginalStop`), DST counts, escape codes (`OSC 7501`), diff tags (`(v0.2)`), and [governance words](STYLE.md#write-for-the-reader-not-the-build) out of openings.
- **Keep the mechanism precise.** Describe the order the developer can observe. For example, *“Vapor starts a replacement, then checks the original session again. If work has resumed, Vapor keeps the original session.”*
- **Put formal receipts in Step 6 (`## Verification & architecture`).** Once engineers know the user job, show the `TLA+` link, `vapor-sim` command, and `p99` benchmark. Define each invariant in one sentence beside its identifier and link directly to `specs/` or `tests/`.

## Open with the durable product (`<= 220` characters)

- Use a single `# <Product Name>` H1 matching canonical Vapor naming (`Vapor`, `Vapor Browser`, `Vapor Forum`, `Vapor Music`, `Cumulus`, `vapor-spec`, `vlint`).
- Write a one- or two-sentence lead (`<= 220` characters) aligned with the registry's `medium` field ([`MESSAGING.md`](MESSAGING.md)). Sentence 1 names the product and user job; Sentence 2 states the core mechanism or platform scope (`macOS 14+, Apple silicon, FSL-1.1-MIT`).
- **Put benefit before implementation noun** in README leads and sibling-suite tables. Introduce sibling tools (`Rex`, `Vapor Browser`, `Cumulus`, `vlint`) by job on first mention, and explain background services (`vapord`) by role before naming ports.
- Keep GitHub About text, package manifests (`package.json`, `Cargo.toml`), Homebrew `desc`, CLI bare output, and website metadata factually aligned with this opening.

## Make "Why" bullets earn their space

- Use a short list when the example leaves an important capability unexplained. Lead each capability bullet with the user benefit before naming the implementation mechanism (*"Switch rate-limited sessions across accounts without losing context"*, then name `vapord`).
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

For a developer tool, write the shared guide in the product README. Let the website add interactions such as resizing a receipt or changing a release target. A reader should be able to predict the result and repeat the check from either page.

- Put the outcome in a bold line below the product name. Follow it with a short explanation. Keep badges and navigation out of that paragraph.
- Under `## Start`, put the primary shell block and its expected output in separate fences. Put the prompt under `### Ask your agent`. Use `## How it compares` for the decision table. Link these sections from the opening of a long guide.
- Import the shared sections at a reviewed commit. Keep the release version tied to the artifact the example uses. A documentation edit can ship independently of a binary.
- Render the same material into HTML, Markdown, and the full agent reference. Verify the [published versions](DOCUMENTATION_GUIDELINES.md#offer-a-copyable-agent-prompt) against the source. Fail on missing or ambiguous sections, a stale command, or a changed prompt.

Products with separate app and website guides can share a product record or a marked section instead. Keep one editable copy of each repeated instruction. Link to the installation page from other pages that only mention setup.

## Quiet layout and pre-merge checklist

Before opening or merging a README pull request, verify every item:

- [ ] H1 uses the canonical product name. The lead (`<= 220` chars) states what the reader gets without praise, diff words (*now, still, v0.2*), or internal proof tokens.
- [ ] Zero authored em dashes (U+2014), zero exclamation marks, sentence case on all headings, and Oxford commas throughout.
- [ ] Quickstart reaches visible output in `<= 3` copyable commands with zero `$ ` prompts, zero interleaved stdout, and zero OS branching.
- [ ] A reader can copy the product-specific agent prompt from the README and the setup page. Both requests give the same stopping point and verification step.
- [ ] Every GitHub URL points to `vaportown/*` (zero stale `hraness/*` links), and every table/heading renders in GitHub Flavored Markdown.
- [ ] Formal invariants (`TLA+`, `Lean 4`, DST seeds) sit under `## Verification & architecture` with working file links, and benchmarks state `p50`/`p99`, `n`, hardware, and exclusions.
- [ ] Prose reads naturally aloud at speaking pace with average sentences of 14 to 18 words (`<= 28` words max).

## Attribution

This seven-step trust architecture builds on the executable-reality README structure pioneered in [Agencity](https://github.com/kousun12/agencity/tree/4beeb6fef202a491959ceef9b1f74d1567349b4c), extended with Diátaxis routing ([`DOCUMENTATION_GUIDELINES.md`](DOCUMENTATION_GUIDELINES.md)) and Tufte analytical evidence standards ([`STYLE.md`](STYLE.md)).
