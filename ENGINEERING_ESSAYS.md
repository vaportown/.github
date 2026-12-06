# Writing engineering essays

Engineering essays across `vapor.town` and `vaportown` repositories teach a transferable systems idea, failure mode, or verification method backed by shipped code and denominated measurements. They combine the production clarity of Stripe and Brandur Leach, the layered intuition-building of Bartosz Ciechanowski, and the analytical rigor of Edward Tufte.

Apply [`WRITING.md`](WRITING.md) and [`STYLE.md`](STYLE.md) to every sentence. [`ARTICLE_COPY.md`](ARTICLE_COPY.md) governs site layout, admission scoring, provenance rendering, and product launch posts; [`GENERATION_STYLE.md`](GENERATION_STYLE.md) holds the prompt contract for AI-drafted text.

## What makes an engineering essay worth publishing

Publish a deep-dive essay only when a developer who never installs Vapor still leaves with a sharper mental model of a real systems problem. Good subjects include in-place account rotation across rate limits, DOM epoch invalidation in `WKWebView`, deterministic simulation testing, and 120 Hz AppKit layer compositing without stock popovers.

An engineering essay is **not**:

- a feature tour or disguised landing page (use an `Introducing <product>` post in [`ARTICLE_COPY.md`](ARTICLE_COPY.md));
- a chronological build diary of commits, refactors, or agent task phases;
- a tutorial setup recipe (use a Diátaxis tutorial or how-to guide in [`DOCUMENTATION_GUIDELINES.md`](DOCUMENTATION_GUIDELINES.md)).

## Metadata and length budgets

| Element | Hard budget | Rules |
| --- | --- | --- |
| **Eyebrow** | 1 to 3 words, `<= 28` chars | Technical category in sentence case (`Systems`, `Verification`, `Browser internals`, `macOS rendering`). Zero `01 //` numbering, slashes, or taglines. |
| **Title (`heading`)** | `<= 68` chars | Sentence case, no trailing period, zero two-part clickbait colons (`Foo: how we revolutionized bar`). Name the concrete failure mode, mechanism, or measured outcome. |
| **Summary (`dek`)** | `<= 180` chars (1 to 2 sentences) | Complete sentence(s) stating the core thesis and the measurable guarantee or boundary demonstrated in the essay. Never write "In this post, we explore...". |
| **Section `h2`** | 4 to 9 words, `<= 65` chars | Sentence case. States the claim, tension, or layer proven in that section (`Why PID polling loses the handoff race`). Ban `Overview`, `Background`, `Conclusion`, and `Final thoughts`. |
| **Provenance note** | Rendered from admission record | Every AI-drafted essay visibly renders `Drafted with AI and reviewed by <reviewer>.` naming the exact independent reviewer. |

## The six-beat architecture

Structure foundational technical essays along six narrative beats. Adapt section titles to the subject, never copying the beat names literally as headings:

### 1. Open on the concrete production or developer scar

Start *in media res* within 150 words on the exact bug, race condition, frame drop, or protocol ambiguity a systems programmer recognizes. Show the concrete symptom immediately:

- two CLI sessions writing to one Git worktree after an HTTP `429`;
- a clicked `@e4` reference hitting a newly mounted Delete button after a React re-render;
- an `NSPopover` stalling ProMotion scrolling to 42 fps.

Delete every throat-clearing preamble about the state of the AI industry, "modern developer workflows", or why reliability matters in general.

### 2. Show why naive fixes fail

Walk through the obvious 10-line fix a competent engineer tries first (`kill -0 <pid>` plus a 500 ms sleep, retrying CSS selectors, or debouncing scroll events). Then show the exact failure case that breaks it:

- PID wraparound or orphaned grandchild processes still holding a lock;
- asynchronous DOM hydration mutating node order between read and click;
- main-thread Core Animation layout invalidation across window servers.

Demonstrating precisely where simpler approaches fail earns the reader's trust for the real design and teaches the underlying systems constraint.

### 3. Build the model in progressive layers

Introduce the architecture from the outside in, adding one dimension of complexity at a time:

1. **State the core invariant in one clear sentence** before naming any struct or symbol (`A replacement session never starts until the prior account's CLI process exits`).
2. **Trace the happy path** across two actors on a clean timeline.
3. **Introduce faults one by one:** crash mid-write, delayed `SIGKILL` reaper, clock skew, or concurrent CLI invocations, showing how the state machine handles each fault.

### 4. Anchor claims in minimal, shipped artifacts

Pair prose with 15 to 35 lines of real, shipped code, wire traces, `TLA+` specifications, or `Lean 4` definitions:

- Link the exact file path and commit SHA or release tag on `github.com/vaportown/*` so readers can inspect the surrounding module.
- Strip unrelated imports, telemetry boilerplate, and error-formatting glue so every visible line carries weight; mark omissions explicitly with a comment (`// error mapping omitted`).
- Define every identifier (`NoStaleOriginalStop`, `JournalBeforeClick`, `--epoch`, `OSC 7501`) in developer English in the sentence immediately preceding or following the code block.

### 5. Pair prose with Tufte-grade visuals and denominated data

Every diagram, interactive stepper, and benchmark table obeys the visual integrity contract in [`STYLE.md`](STYLE.md#present-data-and-visuals-with-tufte-integrity):

- **Diagrams explain mechanisms, not boxes-and-arrows org charts.** Prefer sequence timelines showing exact message ordering, state-transition graphs highlighting forbidden edges, or interactive steppers with keyboard navigation and `prefers-reduced-motion` support.
- **Lie Factor = 1.0.** Bar lengths, frame-time timelines, and area comparisons start at a zero baseline and scale strictly 1:1 with the numbers.
- **Full denominators beside every figure.** State `p50`/`p99`, sample count `n`, chip, OS, and exclusions (`p99 = 1.8 ms over n = 5,000 loopback calls; excludes startup`).
- **Small multiples on locked scales.** Lock comparison panels to identical X and Y axes, retaining zero or unsupported rows so absences stay visible.
- **Budgets vs measurements.** Label enforced CI ceilings (`<= 8.33 ms` 120 Hz frame budget) distinctly from measured runs (`2.9 ms observed p99`). Never put a target threshold in a measured-latency column.
- **Direct labels.** Label lines, bars, and state transitions directly on the canvas rather than forcing readers to decode a detached color key.

### 6. State trade-offs and stop on a runnable receipt

- **Include an explicit scope and trade-offs subsection** (`Where this breaks down`, `Costs and non-goals`). Name what the guarantee costs (an extra `fsync` per click journal entry, `WKWebView` rejecting WebAuthn hardware keys with `NotAllowedError`, or single-host loopback scope).
- **Stop on the last supported fact or receipt.** End with a runnable local command (`cargo test -p vapor-sim -- --nocapture`, `tlc specs/InPlaceRotation.tla`) or final trade-off.
- **Zero summary closers.** Never write a concluding recap paragraph, never write "This underscores / highlights / signals...", and never end on a philosophical aphorism.

## Before and after patterns

| Element | Weak draft (avoid) | Vapor engineering standard (use) |
| --- | --- | --- |
| **Title** | *Unlocking Seamless Agent Reliability: How VaporTown Reimagined Session Management* | *Rotating rate-limited CLI sessions in place without stale stops* |
| **Opening** | *In today's fast-paced AI coding landscape, developers rely on multiple subscriptions. Ensuring robust, seamless handoffs is a pivotal challenge.* | *When Claude Code hits a 5-hour quota ceiling mid-edit, starting a replacement session before the original process exits corrupts `.git/index.lock` within 200 ms.* |
| **Benchmark claim** | *IPC calls are blazingly fast, clocking in under 2 ms cleanly.* | *Loopback `http://127.0.0.1:7845` status calls complete in 0.6 ms `p50` and 1.8 ms `p99` (`n = 5,000`, Apple M3 Max, macOS 15.2; excludes 19 ms daemon startup).* |
| **Formal spec tie-in** | *Vapor is formally verified with `NoStaleOriginalStop` over monotonic fences.* | *`specs/InPlaceRotation.tla` checks `NoStaleOriginalStop`: no delayed stop signal from an old lease kills the rotated session (`tlc` checks all reachable states across crashes and retries).* |
| **Ending** | *Ultimately, this architecture underscores our commitment to thoughtful, battle-tested craft for builders everywhere.* | *Reproduce the 500-seed deterministic simulation locally with `cargo test -p vapor-sim -- --nocapture`.* |

## Pre-publication verification checklist

- [ ] Title (`<= 68` chars) and `dek` (`<= 180` chars) use sentence case with zero two-part clickbait colons, zero em dashes (U+2014), and zero exclamation marks.
- [ ] First 150 words open on a specific failure trace, latency problem, or systems constraint with zero industry throat-clearing.
- [ ] Every code excerpt, `TLA+` module, and CLI command matches shipped `vaportown/*` source (zero stale `hraness/*` links) and defines formal identifiers on first mention.
- [ ] Charts and tables keep Lie Factor = 1.0, zero baselines, locked axes, budgets separated from measurements, and explicit `p50`/`p99` + `n` + hardware denominators.
- [ ] Trade-offs and non-goals appear once at their true scope, and the essay stops on a fact or runnable receipt with zero recap closer.
- [ ] `ArticleAdmission` record passes `assertArticleAdmissions()` with an independent recorded review and visible provenance note.
