# Writing articles

Every `vaportown` and studio site renders articles with a shared information architecture, using components and admission checks owned in the site's source repository. This guide specifies each structural part, post shape, review record, and freshness rule.

- [`STYLE.md`](STYLE.md) and [`WRITING.md`](WRITING.md) govern voice, naming, punctuation, and Tufte data integrity.
- [`ENGINEERING_ESSAYS.md`](ENGINEERING_ESSAYS.md) governs deep-dive technical essays: scar-first openings, naive-fix refutations, code/`TLA+` artifacts, denominated benchmarks, and runnable receipts.
- [`GENERATION_STYLE.md`](GENERATION_STYLE.md) holds the versioned prompt block for models that draft published copy.
- [`MESSAGING.md`](MESSAGING.md) owns canonical product names, portfolio registry records, and social channel character budgets.

The component and validator names below (`heading`, `dek`, `ArticleSources`, `LaunchBeat`, `assertArticleAdmissions()`) describe contracts implemented in each site's repository. `@hraness/design-kit` remains frozen: add no new dependency on it, and keep site components local.

Article and index routes render the host's navigation header before `<main>`; the article's title header lives inside `<article>`. Place breadcrumbs and RSS/Markdown links in the reading column, and assert header presence across public routes in browser checks.

A reader arrives with one question. The title names it, the `dek` states the answer in one or two sentences, and the body proves it.

## Parts of an article

Budgets are ceilings counted on rendered plain text:

| Part | Write | Budget | Avoid |
| --- | --- | --- | --- |
| `heading` | Concrete engineering problem, mechanism, or product introduction in sentence case with no period. | `<= 68` chars target (`70` validator max) | Clickbait, rhetorical questions the post dodges, and two-part `Topic: subtitle` colons. |
| `dek` | One concrete, verifiable thesis in one or two complete sentences. | `<= 180` chars target (`200` validator max) | Section table-of-contents prose ("In this post, we cover...") and claims unsupported in the body. |
| `eyebrow` | Series or post category in sentence case (`Systems`, `Verification`, `Release`, `Integration`). | 1 to 3 words (`<= 28` chars) | `01 //` numbering, slashes, and marketing taglines. |
| `author` | Organization or studio byline (`Vapor` or `Hraness` per host registry). | | Attributing an AI-drafted post to a person who did not rewrite and adopt it. |
| `provenance` | Drafting method and recorded independent reviewer. | | Omitting provenance on any AI-drafted essay or blog post. |
| `toc` | One entry per `h2` only when the post has four or more `h2` sections. | `<= 8` entries | Nested `h3` entries or walls of short links. |
| Body `h2` | Sentence case stating what the section proves or demonstrates. | 4 to 9 words (`<= 65` chars) | Vague signposts: `Overview`, `Background`, `Conclusion`, `Key takeaways`. |
| `ArticleSources` | Primary links the reader can open, storing `checkedOn` verification dates in metadata. | | Secondary blog recaps when the RFC, paper, spec, or repo commit is public. |
| `ArticleRelatedProducts` | Registered sibling integrations only, rendered with canonical name and `short` description. | `<= 3` items | Dumping every repository in the organization. |
| `ArticleCallout` | A material limit or destructive warning required before running an example. | 1 short paragraph | Restating body prose or stacking decorative callouts. |

### Date presentation

Evergreen explanations and engineering essays may hide publication and source-check dates in rendered chrome while keeping chronological release posts dated visibly. Hiding rendered dates never removes `published`, `updated`, or `checkedOn` from structured source records, RSS/Atom feeds, or JSON-LD metadata.

## Post shapes

### Engineering essays and technique posts

Foundational systems essays (`vapor.town/blog/*`, studio technique essays, and product verification deep dives) follow [`ENGINEERING_ESSAYS.md`](ENGINEERING_ESSAYS.md):

1. Open *in media res* on a concrete production bug, race condition, or developer scar within the first 150 words.
2. Show why the naive 10-line fix fails so the architecture earns its complexity.
3. State the invariant in developer English first, then layer concurrency, crashes, or quota boundaries progressively.
4. Excerpt 15 to 35 lines of shipped Rust, Swift, TypeScript, `TLA+`, or `Lean 4` pinned to a `vaportown/*` commit or tag, defining every identifier nearby.
5. Present Tufte-grade diagrams and benchmarks with Lie Factor = 1.0, shared axes, budgets separated from observed latencies, and explicit `p50`/`p99` + `n` + hardware denominators.
6. State explicit non-goals and end on the last supported fact or a runnable local command (`cargo test -p vapor-sim`, `swift test`, `tlc`) with zero summary closer.

### Introducing a product

Title: `Introducing <Product Name>`, published at a permanent URL on the product's host with `readerJob: "decide whether to try it"`.

- Open with a concrete developer scenario, then walk through one real workflow using shipped names (`Vapor`, `vapor`, `vapord`, `Vapor Browser`, `vapor-browser`).
- Show inputs, commands or UI actions, and observable output, paired with OS requirements (`macOS 14+, Apple silicon`), license (`FSL-1.1-MIT`), and scope boundaries.
- Include one or two captioned captures or interactive controls demonstrating shipped behavior with full keyboard access, mobile readability at 375 px, and `prefers-reduced-motion` support.
- Place sources and the provenance note above the closing call to action (`Download for macOS`, `Install the CLI`, or `Read the quickstart`). Retired products carry no introduction post.

#### Launch beats and `LaunchFacts`

Campaign films and launch social threads derive from 7 to 10 structured beats (40 to 60 words each) backed by a single typed `LaunchFacts` module:

| Part | Count | Job |
| --- | --- | --- |
| `what` | 1 | Direct statement of what the product does, with zero rhetorical questions or "here is why" teasers. |
| `does` | 1+ | One concrete capability per beat, paired with a specific UI state, CLI trace, or diagram. |
| `how` | 1 | Core mechanism in exact developer English. |
| `who` | 1 | Who benefits and who should pick a different tool. |
| `vision` | 1 | Concrete engineering roadmap direction. |
| `limits` | 1 | Current scope boundaries stated once positively (kept on the site and launch post; excluded from standalone social posts). |
| `status` | 1 | Shipped release version, platforms, and canonical URL without tracking parameters. |

```ts
type LaunchBeat = {
  id: string;
  part: "what" | "does" | "how" | "who" | "vision" | "limits" | "status";
  headline: string;        // <= 68 chars, sentence case, no period; uses {fact} keys
  post: string;            // <= 250 chars; standalone claim using {fact} keys
  visual:
    | { kind: "mockup"; id: string; state: Record<string, string> }
    | { kind: "clip"; scene: string }
    | { kind: "diagram"; src: string };
  alt: string;             // <= 125 chars describing rendered state
  facts?: string[];
  detailHref?: string;
  socialPost?: string;     // narrower self-contained truth when `post` relies on a caveat
  social?: boolean;        // false excludes the beat from social channels
};

type LaunchFacts = Record<string, { value: string; source: string }>;
```

- **Single source for numbers.** Store every version, size, frame rate, seed count, latency, and price once in `LaunchFacts`; reject hardcoded digits inside beat strings.
- **Standalone truth on social channels:** Every social post must be true on its own without disclaimers, hashtags, emoji, exclamation marks, em dashes (U+2014), or `1/n` thread counters.

### How one product uses another

Title: `How <Consumer> uses <Provider>`, published on the consumer's host only when a reviewed relation exists in the portfolio registry:

1. **The user job** inside the consumer product.
2. **What the provider does** in two sentences for an unfamiliar reader.
3. **The integration boundary:** exact CLI flags, HTTP/IPC route, or Swift/Rust package call.
4. **Measured outcome:** what the user gains and what latency or setup cost it adds.
5. **Limits:** what remains outside the integration, stated once.
6. **Next links:** canonical links to both repositories and documentation once both routes are live.

### Provider hub page

A foundational package or daemon may host a `Built on <Provider>` index listing registered consumers with their registry relation sentence and `How <Consumer> uses <Provider>` link. Keep the hub dry; do not duplicate full post bodies.

## Words, numbers, and naming

- Enforce zero authored em dashes (U+2014) and zero exclamation marks across titles, `dek` lines, body text, captions, and `alt` attributes.
- Enforce the [banned AI-slop and self-grading lexicon](STYLE.md#banned-ai-slop-and-self-grading-lexicon) and the [backstage governance rules](STYLE.md#write-for-the-reader-not-the-build) in `STYLE.md`. An engineering essay may define a state-machine term once when that mechanism is its subject.
- Follow [canonical Vapor naming](STYLE.md#vapor-product-and-command-names) (`Vapor`, `Vapor.app`, `Vapor Browser`, `Vapor Forum`, `Vapor Music`, `Rex`, `vapor`, `vapord`, `vapor-browser`; never `VaporTown` in prose).
- Render versions and release statuses (`In development`, `Preview`, `Beta`, `Latest release: vX.Y.Z`, `Paused`, `Retired`) from release metadata, never typed manually into prose.

## Dual-use and authenticated browser tools

Articles covering `Vapor Browser` or any tool touching authenticated sessions or user messages:

- demonstrate automation strictly on the user's own accounts and authorized workspaces;
- highlight human login handoffs (`vapor-browser login --message "..."`), confirmation gates, and local credential isolation;
- state directly what the tool refuses to do (never entering passwords or payment details, never bypassing CAPTCHAs, never pitching scraping or bulk outreach).

## Provenance note, admission, and freshness

- **Visible provenance.** Render `Drafted with AI and reviewed by <reviewer>.` from metadata, naming the independent AI model (`Claude Opus 4.6 editorial review`) or `human-editor`. Never label AI review as human review, and keep `humanReview: null` unless a person reviewed the draft.
- **Quarantine-first admission.** New articles start `quarantined` (`noindex`, excluded from sitemaps, feeds, `/llms.txt`, and `/blog` indexes) until `assertArticleAdmissions()` passes:
  - six rubric scores (`0` to `2`) summing to `>= 9` with zero `0`s;
  - an independent reviewer (`reviewerType !== "author"`);
  - verified primary sources with `checkedOn` dates, at least two observations beyond source paraphrase, and explicit refresh triggers.
- **Freshness cadence:** Every record carries `reassessOn` set 28 to 56 days after `review.reviewedOn` plus concrete refresh triggers (release tag bump, protocol change, or product rename). Update `updated` only when substantive content changes.

## Pre-publish check

Read the title, `dek`, and opening 150 words aloud. Open every linked primary source and `vaportown/*` file URL to confirm exact match. Inspect light and dark mode at `1280px` and `375px` widths, verify horizontal code scroll, and run `assertArticleAdmissions()` plus the copy-hygiene check.

## Agent block for repositories

Repositories that publish articles carry the `hraness-articles` block from [`AGENTS.md`](AGENTS.md). Sync that block verbatim from `vaportown/.github/AGENTS.md`.
