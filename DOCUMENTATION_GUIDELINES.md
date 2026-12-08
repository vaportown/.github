# Documentation guidelines

Documentation across `vaportown` repositories helps a developer learn a skill, complete a task, look up an interface fact, or understand how a system works. Choose the reader's job before choosing the page shape. Keep every claim inside the shipped behavior and evidence that support it.

This is the canonical documentation contract in `vaportown/.github`. It governs `docs/`, websites, CLI `--help` text, API references, Agent Skills, runbooks, and architecture notes. [`README_GUIDELINES.md`](README_GUIDELINES.md) specializes the repository front door; [`STYLE.md`](STYLE.md) and [`WRITING.md`](WRITING.md) govern voice, naming, and data presentation.

## Keep the four Diátaxis quadrants pure

[Diátaxis](https://diataxis.fr/) separates documentation into four quadrants defined by what the reader is trying to do right now:

| Reader need | Quadrant | Contract and hard rules | Vapor example |
| --- | --- | --- | --- |
| Learn by doing a first run | **Tutorial** | `<= 3` copyable commands to the first visible output. Zero OS, shell, or flag branching on the main path. Concrete checkpoint output after the run. | Install the daemon (`vapor daemon install`), add harnesses (`vapor pool import`), and launch `vapor claude` |
| Accomplish a specific goal | **How-to guide** | Verb-first title naming a real goal. Assumes a working install, branches only where operational state differs, and ends with a verification check and recovery command. | Hold routing to a harness (`vapor pool hold <id>`) or hand off a browser login |
| Look up an exact contract | **Reference** | Dry, tabular or structured entries mirroring the CLI, HTTP/IPC route, Swift/Rust API, or config file. States type, default, valid values, side effects, and error codes. | `vapor-browser` subcommands, `--epoch` rules, exit codes 0 through 5, and JSON schemas |
| Understand why and how | **Explanation** | Reasoned architecture, state-machine trade-offs, threat models, and comparisons against alternatives. Zero step-by-step setup recipes mixed into the argument. | How `vapord` switches a session to another harness in place without stale stop races |

Use the [Diátaxis compass](https://diataxis.fr/compass/) when a draft feels muddy. Decide whether the page serves action or understanding, and first-time learning or daily work.

Give every page (or clearly bounded section in a small package) one dominant quadrant. Link across quadrants instead of pasting reference tables into a tutorial or burying a setup recipe inside an architectural essay. A small CLI need not create four empty folders; use the smallest file tree that keeps the four jobs distinct.

## Write each quadrant to its exact standard

### Tutorials (`<= 3` commands, zero branching)

A [tutorial](https://diataxis.fr/tutorials/) builds confidence through one repeatable, end-to-end exercise:

- **Reach first visible output in three commands or fewer.** Pick one supported default path (such as macOS on Apple silicon) and run straight to an observable result. Link alternative package managers, Linux daemon setups, and custom flags below the main run.
- **State prerequisites up front** in one compact line before Step 1: OS version, hardware, required local runtime, and whether an active provider login is needed.
- **Show checkpoint output** immediately after the command so the learner can confirm their terminal or window matches a healthy run without guessing.
- **Identify side effects and cleanup** before commands that write config files, store Keychain items, or start background daemons (`vapord`).
- **Explain background services by job first.** Introduce `vapord` by what it manages before naming config paths, and keep localhost ports (`127.0.0.1:7845`) in reference tables or trust-boundary notes rather than step titles.

### How-to guides (goal-oriented recipes)

A [how-to guide](https://diataxis.fr/how-to-guides/) solves one real task an experienced user already wants to perform:

- **Title the page with an imperative verb and exact object:** write `Authenticate a persistent profile in Vapor Browser`, never `Authentication` or `Profiles overview`.
- **Start from a declared baseline** rather than repeating `brew install` on every page; link the quickstart for new readers.
- **Number every action step**, starting each step with an imperative verb and placing any condition before the command (`If the tab requires two-factor login, run:`).
- **Include verification and recovery.** Show the command (`vapor doctor`, `vapor-browser snapshot tab_1`) that confirms success, plus the `✗ / →` recovery path on failure.

### Reference (dry, complete, tabular)

[Reference](https://diataxis.fr/reference/) is consulted at speed while writing code or debugging:

- **Mirror the public interface structure:** group by CLI subcommand, configuration section, IPC message, HTTP route, or exit code.
- **Document every parameter's full contract in consistent columns or fields:**
  - **Type and units** (`integer (ms)`, `path`, `enum: human | agent | quiet`).
  - **Default behavior**, explicitly distinguishing an omitted key, an empty string, and an explicit `false` or `0`.
  - **Side effects:** disk writes, Keychain reads, network calls, `vapord` restarts, permission prompts, or provider API spend.
  - **Exit and error codes** matching [`CLI_MENU_STYLE.md`](CLI_MENU_STYLE.md).
- **Keep prose neutral and terse.** Delete motivational intros, adjectives, and narrative walkthroughs; add short, deterministic input/output snippets only to disambiguate edge cases.
- **Generate from source where practical** (from CLI verb registries, JSON Schemas, or Rust/Swift types) and assert in CI that documented flags match `--help` output.

### Explanation (architecture, trade-offs, and proofs)

[Explanation](https://diataxis.fr/explanation/) answers *why* the system is shaped the way it is:

- **Step down the [three-altitude ladder](STYLE.md#step-down-the-three-altitude-ladder).** Open on the user-visible failure mode (Altitude 1) and trace the everyday cause-and-effect model (Altitude 2) before introducing wire frames or formal specs (Altitude 3).
- **Connect formal models to runtime behavior.** Explanations, `## Verification & architecture` sections, and [`ENGINEERING_ESSAYS.md`](ENGINEERING_ESSAYS.md) house `TLA+` invariants, `Lean 4` theorems, simulation suites, and `OSC 7501`. Define each formal identifier in developer English on first mention and link its source file.
- **State explicit trade-offs and non-goals:** explain what the design sacrifices (platform scope, extra `fsync` latency, `WKWebView` hardware-key constraints) and when an alternative tool fits better.

## Enforce copy-buffer hygiene

Developers and coding agents copy code blocks directly into terminals and scripts. Broken copy buffers erode trust immediately.

- **Never put `$ `, `% `, or `> ` shell prompts inside copyable command blocks.** Write bare executable commands with explicit `bash` or `sh` syntax tags.
- **Never interleave stdout inside copyable command blocks.** Put expected output in a separate `text` or `json` block below, or exclude output from the copy payload.
- **Copy complete, runnable inputs.** Never put `...` inside a copyable snippet, and include required imports, filenames, or subcommand flags so the snippet runs as pasted.
- **Use safe, recognizable placeholders** (`tab_1`, `work@example.com`, `/path/to/repo`) and state how to obtain real values. Never publish real tokens, personal home-directory paths, or internal hostnames.
- **Offer tabs only for tested, supported paths.** Do not add Linux, Windows, or npm tabs to a macOS-only native tool.

## Maintain HTML, Markdown twin (`.md`), and `/llms.txt` parity

Human readers browse rendered HTML; coding agents fetch `.md` routes and `/llms.txt` indexes. Both audiences must receive identical facts.

- **Single source of truth.** Render every public doc page, its raw `.md` twin (`/docs/cli.md`), and its `/llms.txt` entry from one underlying content tree.
- **Zero factual drift across representations:** Commands, flags, versions, defaults, limits, and links must match across HTML, `.md`, CLI `--help`, and Agent Skills. Add an automated check (`verify:public` or unit tests) that fails CI when routes, headings, or code blocks diverge.
- **Format `/llms.txt` cleanly:** List the product's registry `meta` and `long` summary followed by grouped, task-descriptive links to raw `.md` pages without marketing filler.

## Choose callouts and navigation with restraint

- **Callouts follow consequence:**
  - `Note`: brief supporting context that does not alter the procedure.
  - `Tip`: an optional keyboard shortcut or faster flag.
  - `Warning` / `Caution`: precedes irreversible deletion, credential exposure, paid spend, or stopping sessions. Title the callout with the exact risk (`Stops active sessions on that harness`).
- **Never stack consecutive callouts** or hide a mandatory procedural step inside a note.
- **Expose semantic landmarks and stable anchors.** Keep heading slugs deterministic and highlight the active route. Test keyboard access for tabs, disclosures, and copy buttons at 375 px width and 200% zoom.

## Describe shipped reality

- Bind every guide to the current shipped release in the present tense. Keep historical diffs (`Added in v0.3.0`, `Replaced X with Y`) in `CHANGELOG.md` and dedicated migration guides.
- Name which entry point supports a behavior whenever `Vapor.app`, `vapor`, `vapord`, and `vapor-browser` differ in scope.
- Place trust boundaries beside the step that crosses them: Keychain access, loopback daemons (`127.0.0.1:7845`, `127.0.0.1:7846`), provider requests, file writes, and `Privacy & Security` panes.
- All GitHub repository, release, and raw file URLs across Vapor documentation must point to `vaportown/*` with zero stale `hraness/*` references.

## Verify changed documentation before merge

1. **Check quadrant purity:** confirm the page has one Diátaxis job and does not mix tutorial steps, flag tables, and architecture history.
2. **Run the commands:** execute changed quickstart and how-to commands against the built binary, recording the environment and naming any unverified provider path.
3. **Audit copy hygiene and style:** check against [`STYLE.md`](STYLE.md) for zero authored em dashes (U+2014), zero exclamation marks, sentence case, Oxford commas, explicit denominators, and zero governance leaks.
4. **Verify surface parity:** run the repository's doc, link, `.md` twin, and `/llms.txt` checks (`check:fast`, `verify:public`, or `pytest` / `bun test`).

## Adopt in repository `AGENTS.md` and `CONTRIBUTING.md`

GitHub does not copy organization `.github/AGENTS.md` files into sibling repository clones. Link these guidelines explicitly in each repository's root `AGENTS.md` and `CONTRIBUTING.md`:

> Follow the [`vaportown` documentation guidelines](https://github.com/vaportown/.github/blob/main/DOCUMENTATION_GUIDELINES.md) on every doc surface. Keep tutorials (`<= 3` commands, zero branching), how-to recipes, dry parameter reference, and explanation distinct. Strip `$ ` prompts and stdout from copyable blocks, and maintain HTML, `.md`, and `/llms.txt` parity.

Consult Stripe's [Accept a payment quickstart](https://docs.stripe.com/payments/accept-a-payment), [CLI reference](https://docs.stripe.com/stripe-cli/reference), and Daniele Procida's [Diátaxis specification](https://diataxis.fr/) for structural patterns. Borrow their reader routing, copyable snippets, and explicit parameter side effects rather than external visual chrome.
