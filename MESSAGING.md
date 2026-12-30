# Messaging

This guide defines how `vaportown` and studio products name themselves, structure value propositions, and map one verified messaging record onto every surface. [`STYLE.md`](STYLE.md) and [`WRITING.md`](WRITING.md) govern sentence craft; [`README_GUIDELINES.md`](README_GUIDELINES.md), [`DOCUMENTATION_GUIDELINES.md`](DOCUMENTATION_GUIDELINES.md), [`ARTICLE_COPY.md`](ARTICLE_COPY.md), and [`ENGINEERING_ESSAYS.md`](ENGINEERING_ESSAYS.md) govern page shapes.

Each product carries one canonical messaging record in the portfolio registry (`vapor.town` product metadata and [hraness.com/portfolio.json](https://hraness.com/portfolio.json)). Landing pages, GitHub descriptions, package manifests, Homebrew formulas, CLI bare screens, README leads, and `/llms.txt` summaries derive from that record. Change the record first and let downstream surfaces follow it.

## Who is speaking

We build developer tools, native macOS software, and agent infrastructure, and we publish what we learn building them.

- Speak as the product suite (`Vapor`) or the studio (`Hraness`, or `we`) according to the host site.
- Name Ben Guo on the studio about page and on personally authored essays. Never present a multi-repo suite as a hobby script, and never pretend a small studio is a 500-person enterprise.
- Show care through inspectable artifacts: runnable quickstarts, `TLA+` and simulation suites, 120 Hz Rex-native views, signed Sparkle releases, `.md` twins, and denominated benchmarks.

## Voice principles

Write with quiet, builder-to-builder authority: direct, technically exact, curious about the lineage of computing, and free of hype.

1. **Lead with category and capability.** Use a 2-to-4-word eyebrow (`Mac app and CLI`), and state what a stranger can do in the H1's first eight words ([`STYLE.md`](STYLE.md#step-down-the-three-altitude-ladder)).
2. **Show one real artifact above the fold.** Render the actual Rex-native interface on representative state, an interactive protocol timeline, or a real CLI run. Never use a `--help` dump, checksum block, or marketing illustration in place of the product.
3. **Substitute numbers for adjectives.** Replace hype words with numbers, units, and boundaries from the build or benchmarks (`120 Hz ProMotion scroll`, `p99 = 1.8 ms loopback`).
4. **Name the exact job.** Saying "for AI agents" distinguishes nothing. State the exact operation the developer or agent completes (`routes Claude Code, Codex, and Antigravity across your harnesses without mid-edit collisions`).
5. **Hold the technical precision floor.** Translate internal governance words into exact developer English, never into folksy vagueness ([`STYLE.md`](STYLE.md#write-for-the-reader-not-the-build)).
6. **Keep one noun per concept.** Use `harness`, `session`, `profile`, and `snapshot` consistently across marketing pages, native UI, CLI help, and docs. A `profile` is a browser profile only.
7. **State each limit once, positively.** Say when the product is the wrong choice (`macOS 14+ on Apple silicon for native UI; Linux hosts run vapord headless`). Candor costs one sentence and makes every other claim believable.
8. **Credit precedents sparingly.** Cite at most one primary paper per product when directly extending it, inside an explanation or essay rather than a hero.

### Precedents worth knowing

Cite one only when the product directly extends the idea, and verify author, title, venue, and date at the primary source:

| Idea | Primary work | Fits a product that |
| --- | --- | --- |
| Memex and associative trails | Vannevar Bush, "As We May Think," *The Atlantic Monthly*, July 1945 | maintains a personal research graph or linked trail |
| Man-computer symbiosis | J. C. R. Licklider, "Man-Computer Symbiosis," *IRE Transactions on Human Factors in Electronics*, March 1960 | pairs human judgment and machine execution on one shared task |
| Augmenting human intellect | Douglas Engelbart, "Augmenting Human Intellect: A Conceptual Framework," Stanford Research Institute, October 1962 | builds high-bandwidth interactive instruments for technical work |
| Personal dynamic media | Alan Kay and Adele Goldberg, "Personal Dynamic Media," *Computer*, March 1977 | turns the computer into an inspectable, malleable medium |
| Direct constraint manipulation | Ivan E. Sutherland, "Sketchpad: A Man-Machine Graphical Communication System," *AFIPS Spring Joint Computer Conference*, May 1963 | edits visual structure and explicit constraints together |
| Homebrew personal computing | Gordon French and Fred Moore, *Homebrew Computer Club Newsletter*, Issue 1, March 15, 1975 | keeps schematics, local tools, and software open to builders |
| Composable CLI tools | M. D. McIlroy, E. N. Pinson, and B. A. Tague, "UNIX Time-Sharing System: Foreword," *Bell System Technical Journal*, July-August 1978 | exposes narrow, scriptable command-line primitives |
| Universal linked documents | Tim Berners-Lee, "Information Management: A Proposal," CERN, March 1989 | addresses state and documents directly by URL |
| Local-first ownership | Martin Kleppmann, Adam Wiggins, Peter van Hardenberg, and Mark McGranaghan, "Local-first software," *ACM SIGPLAN Onward*, October 2019 | stores primary state on local disk with optional peer sync |
| Working in public | Nadia Eghbal, *Working in Public*, Stripe Press, 2020 | ships open-source software and verified engineering notes |

The unified Vapor manifesto and intellectual lineage live at [vapor.town/vision](https://vapor.town/vision) and [vapor.town/vision.md](https://vapor.town/vision.md), maintained on the Mission substrate alongside [vapor.town/buildlog](https://vapor.town/buildlog).

## Canonical names

Every product record defines exact name forms:

- `names.name`: canonical prose name (`Vapor`, `Vapor Browser`, `Vapor Trail`, `Vapor Forum`, `Vapor Music`, `Rex`, `Cumulus`, `vapor-spec`, `vlint`, `DAWN`, `VaporCut`, `Textmock`). Use `Vapor.app` when distinguishing the macOS application bundle from the CLI or suite.
- `names.catalog`: uppercase display token (`VAPOR`, `CUMULUS`, `VAPOR-SPEC`, `VLINT`, `DAWN`) used strictly in catalog tables that set every entry in all-caps.
- `names.command`: executable binary or daemon token (`vapor`, `vapord`, `vapor-browser`, `trail`, `cumulus`, `vlint`), always formatted in inline `` `code` ``.
- `names.formerly`: retired historical names, surfaced only in redirects, changelogs, or explicit migration notes.

### Naming prohibitions

- **Never write `VaporTown` (CamelCase) in prose, headings, UI labels, or metadata.** `Vapor` is the product suite; `vaportown` is the GitHub organization (`github.com/vaportown/*`); `vapor.town` is the web domain.
- Never use a repository slug (`vapor-mac`, `vapor-plugin-claude-reset`) or domain name as a prose product noun when a canonical name exists.
- Never leave stale `hraness/*` GitHub repository URLs in Vapor install snippets, badges, or documentation links.

## The messaging record

Limits are character ceilings; write shorter lines whenever fewer words carry the full fact:

| Field | Budget | Form and rules | Surfaces |
| --- | --- | --- | --- |
| `category` | `<= 32` chars, 2 to 4 words | Noun phrase in sentence case, no period, zero `01 //` numbering or slashes. | Hero eyebrow, listing category, App Store subtitle |
| `tagline` | `<= 60` chars, 5 to 10 words | Complete sentence or verb-led capability statement with one verifiable claim, no product name, no period in H1 display. | Default hero H1, `<title>` suffix, share card, Product Hunt tagline |
| `short` | `<= 80` chars | Verb or noun phrase with no leading article, no product name, and no trailing period (`{name}: {short}`). | Portfolio cards, sibling cards, CLI bare line 1, Homebrew `desc` |
| `meta` | 110 to 160 chars | One or two complete sentences naming the product and one concrete capability or boundary. | `<meta name="description">`, Open Graph description, JSON-LD, GitHub About, npm/Cargo description, `/llms.txt` summary |
| `medium` | `<= 220` chars (20 to 40 words) | One or two complete sentences: Sentence 1 states user job and outcome; Sentence 2 names the core mechanism or platform scope. | README opening lead, default hero subhead, directory listings |
| `long` | `<= 1,000` chars (100 to 160 words) | Single paragraph stating the developer problem, what the product does, its mechanism, platform scope, and one concrete proof. | App Store / Chrome Web Store body lead, `/llms.txt` introduction, press kits |
| `hero` | H1 `<= 60`, subhead `<= 240`, CTAs `<= 28` | Optional route override: 1 primary CTA + at most 1 secondary CTA (`Verb + object` in sentence case) + 1 friction-reducing microcopy line. | Product homepage hero |

- Draft `long` first, then cut down to `medium`, `meta`, `short`, and `tagline` using the exact same nouns.
- Every field obeys [`STYLE.md`](STYLE.md): zero authored em dashes (U+2014), zero exclamation marks, Oxford comma, sentence case, zero slop words, and zero governance leaks.
- Keep `tagline` and `short` unique across the portfolio. Render dynamic facts (`vX.Y.Z`, binary size, OS floor, license) from release metadata rather than hardcoding versions in prose.

## Listing and social channel budgets

| Channel | Field | Source field | Limit |
| --- | --- | --- | --- |
| Product Hunt | Tagline / Description / Tags | `tagline` / `medium` / `category` | `60` / `260` chars / `3` tags |
| Homebrew | `desc` | `short` (capitalized first letter, no trailing period) | `79` chars |
| App Store | Subtitle / Promotional / Description | `category` / `meta` / `long` + features | `30` / `170` / `4,000` chars |
| X | Launch thread post / Profile bio | Beat `post` / `meta` | `280` weighted chars (`23` per URL) / `160` chars |
| Bluesky | Launch post | Beat `post` | `300` chars |
| Threads | Launch post | Beat `post` | `500` chars |
| LinkedIn | Launch post / Page tagline | Combined beats / `short` | `3,000` chars (`210` above fold) / `120` chars |
| Video captions (9:16) | Per-beat caption | Beat `post` | `2` lines of `42` chars |
| Image `alt` text | Every channel | Beat `alt` | `<= 125` chars |

- Show HN titles/bodies and Product Hunt maker comments are written directly by a person from a verified `LaunchFacts` sheet, never auto-posted by an agent.
- Strip tracking query parameters (`utm_*`) from all canonical links.

## Landing page anatomy

1. **Hero:**
   - Eyebrow (`category`, 2 to 4 words, zero `01 //` slashes) and H1 (5 to 10 words, `<= 60` chars).
   - Subhead (20 to 40 words, 1 to 2 sentences: outcome then mechanism) plus 1 primary and at most 1 secondary CTA (`Download for macOS`, `Install the CLI`).
   - One friction-microcopy line (`macOS 14+, Apple silicon, FSL-1.1-MIT · Credentials stay in Keychain`) and one real rendered interface or CLI run.
2. **Core capabilities:** 3 to 4 feature cards (`<= 5`-word title, 18-to-35-word body) with varied sentence openings pairing one developer outcome with one mechanism or metric.
3. **How it works:** Progressive walkthrough of a real workflow (`<= 3` steps or interactive state diagram).
4. **Verification and performance:** Denominated Tufte benchmarks (`p50`/`p99`, `n`, chip/OS, budget vs measured) and links to `TLA+` / DST suites where applicable.
5. **Comparison and limits:** Decision matrix against real alternatives, plus explicit platform and scope boundaries stated once positively.
6. **Get started footer:** Single repeatable install or download CTA and clean navigation links matching header/Markdown labels.

## Pre-ship messaging audit

- [ ] First eight words of the hero H1 tell a stranger what they can do.
- [ ] Eyebrow uses 2 to 4 words (`<= 32` chars) with zero `01 //` slashes. Hero shows at most two `Verb + noun` CTAs plus friction microcopy.
- [ ] Every claim passes the Swap Test, uses numbers instead of adjectives, and avoids both leaked governance terms and folksy vagueness.
- [ ] Canonical Vapor naming holds everywhere (zero `VaporTown` CamelCase in prose; zero stale `hraness/*` GitHub links).
- [ ] Zero authored em dashes (U+2014), zero exclamation marks, sentence case, and Oxford commas across all fields.
