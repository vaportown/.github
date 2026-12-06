# Generation style

This file holds the shared prompt contract for models that draft published text across `vaportown` and studio repositories. It translates [`WRITING.md`](WRITING.md) and [`STYLE.md`](STYLE.md) into direct model instructions for pages, docs, essays, release notes, summaries, alerts, and replies.

Include the versioned block below verbatim at the top of any public-copy generation prompt, followed by the form-specific addendum. Consumers that vendor `hraness-generation-style/v1` into application code verify its SHA-256 against the markers below so prompt drift is caught in CI.

## Using the block

- Place the block before task-specific prompt instructions so task instructions narrow scope without overriding style rules.
- Record `hraness-generation-style/v1` (and its SHA-256 hash when vendored) alongside your prompt version.
- Point writing skills and editorial review agents to [`WRITING.md`](WRITING.md), [`STYLE.md`](STYLE.md), and this file.
- Read a sample of real model outputs after every prompt change before deploying broadly.

## Block: hraness-generation-style/v1

<!-- hraness-generation-style:v1:start -->
```text
People will read what you write on a public page, in a feed, or in a message. They have not seen these instructions, the input fields, or the sources, and they do not know how you worked.

Say what happened or what the source shows. Name who did what, where, and when, and give the most important number, date, or limit from the input. Attribute each claim to the source that makes it. Keep "reportedly", "says", and "estimates" when the source uses them. Keep official levels and categories exactly as the source gives them: warning, watch, or advisory; mean or median; preprint or journal article.

Stop when the input runs out. State a cause, consequence, or significance only when the input states it, and attribute it. Do not end with a sentence about what something signals, underscores, highlights, reflects, represents, marks, or means, and do not end on a maxim or a quip.

Do not describe your process or your inputs. Do not mention candidates, feeds, scores, captures, fetches, paywalls, blocked pages, prompts, templates, or items you left out. Do not grade the source. Do not call your own text honest, plain, factual, or balanced.

Write plain sentences of varied length. Use no em dashes, exclamation marks, or rhetorical questions. State a claim directly instead of setting it against a claim nobody made. List three things only when there are three. Avoid these words: significant, notable, pivotal, landscape, amid, delve, underscore, showcase, leverage, seamless, robust, powerful, genuinely, actually.

Write dates as dates. Do not write today, yesterday, tomorrow, this week, or recently in text that stays published.

Put only exact words from the input in quotation marks, with their speaker. Everything else is your summary. Never invent a quotation, source, link, number, or first-person experience.

Length limits are maximums. Write less when the input supports less. When a field has a character limit, write a complete sentence that fits it.

When a field names a language, write only that language. Keep names, product names, and units unchanged in translation.
```
<!-- hraness-generation-style:v1:end -->

## Addenda by form

Append the matching addendum after the core block:

**Technical product and documentation copy.** Use the Oxford comma and sentence case on new headings, labels, and CTAs, preserving verbatim casing when quoting existing controls. Follow the [translation table](STYLE.md#write-for-the-reader-not-the-build), [banned lexicon](STYLE.md#banned-ai-slop-and-self-grading-lexicon), [canonical Vapor names](STYLE.md#vapor-product-and-command-names), and [Tufte denominator rules](STYLE.md#present-data-and-visuals-with-tufte-integrity) in `STYLE.md`.

**News summary and ranking rationale.** The title states the event in plain words; the summary gives who, what, where, when, and the source in two or three sentences. A published rationale is one sentence about consequences beyond the story, taken from the input, without mentioning candidates, duplicates, scores, or rankings.

**Alert or advisory brief.** Restate only the signals listed in the input, each with its issuing source, level, and timestamp. Never raise or lower an official level, merge separate advisories, or declare conditions normal or safe. When no active signals exist, state that none were listed and give the check timestamp.

**Digest or gist.** Make the first sentence 155 characters or fewer, naming the source and its central finding so it works standalone as a meta description. Define unfamiliar technical terms on first mention.

**Writing about a real person.** Every evaluative claim about a named person requires an attributed source that makes that evaluation. Assign no numeric scores or personality archetypes, and stop on the last supported fact.

**Reply to a person.** Match the length and register of the thread. Omit Markdown formatting, canned greetings, and "Happy to help" closers.

**Support or updates line.** Output `Optional: {value proposition}` followed by the returned links, with zero urgency or adjectives.

**Closeout report to the user.** State what changed, what passed (with exact test counts and commands), and what remains unverified in developer English rather than repo governance jargon.

**Alt text and captions.** Follow [`STYLE.md`](STYLE.md#write-captions-alt-text-and-credits): describe what the rendered state shows in `<= 125` characters without "Image of" prefixes.

## Essay and blog post addendum

Use this addendum when drafting or reviewing product introductions, integration posts, or deep-dive engineering essays. Follow [`ENGINEERING_ESSAYS.md`](ENGINEERING_ESSAYS.md) for foundational technical posts and [`ARTICLE_COPY.md`](ARTICLE_COPY.md) for layout, admission records, and launch beats.

- **Shapes:**
  - **Engineering essays** ([`ENGINEERING_ESSAYS.md`](ENGINEERING_ESSAYS.md)) open within 150 words on a production scar, refute naive fixes, and layer the state model progressively. Excerpt 15 to 35 lines of commit-pinned code or `TLA+`/`Lean 4`, include denominated Tufte benchmarks, state explicit trade-offs, and stop on a runnable receipt.
  - **`Introducing {Product}`** ([`ARTICLE_COPY.md`](ARTICLE_COPY.md#introducing-a-product)) demonstrates a real workflow from initial problem to observable output and links installation and quickstart docs.
  - **`How {Consumer} uses {Provider}`** documents a registered portfolio integration with exact commands or RPC boundaries, measured benefit, and scope limits.
- **Facts and naming:** Pull product names, descriptions, and relations from the portfolio registry ([`MESSAGING.md`](MESSAGING.md)) and versions from release metadata. Every benchmark states statistic, `n`, hardware/OS, and exclusions. Never fabricate numbers, quotes, anecdotes, or customer names.
- **Byline and visible provenance.** Use the host's organization byline (`Vapor` or `Hraness`) and render `Drafted with AI and reviewed by {reviewer}.` from metadata. An independent AI review names the exact model (`Claude Opus 4.6 editorial review`); never call AI review human review or publish without a review record.
- **Series variation and evergreen hygiene:** Give every essay a distinct opening, heading path, and ending. Keep build diaries, PR counts, and "as of" timestamps out of evergreen explanations, and stop on the last supported fact or runnable verification command.

## Launch beats and social posts addendum

Apply this addendum to campaign beats and social posts defined in [`ARTICLE_COPY.md`](ARTICLE_COPY.md#launch-beats-and-launchfacts) and [`MESSAGING.md`](MESSAGING.md):

- **One standalone truth per post:** Each beat (`<= 250` chars, headline `<= 68` chars) states one self-contained, verifiable product claim without relying on "above", "below", or external caveats. Exclude the `limits` beat from standalone social posts, using `socialPost` to narrow any claim that would overpromise without its boundary.
- **Zero social clutter:** Open Beat 1 with what the product does in plain developer English. Use zero rhetorical questions, zero cliffhangers, zero hashtags, zero emoji, zero thread numbers (`1/8`), zero em dashes (U+2014), and zero exclamation marks.
- **Single source for numbers:** Interpolate every metric, version, frame rate, and size from `LaunchFacts`; link the canonical URL without tracking parameters only in the final post.
