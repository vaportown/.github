<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://vapor.town/brand/vapor-mark-dark.svg">
  <img src="https://vapor.town/brand/vapor-mark-light.svg" alt="Vapor" width="72" height="72">
</picture>

# Vapor

Run Claude Code, Codex, Antigravity, and OpenCode from one prompt on macOS or Linux. Vapor opens each session in its own Rex pane so you can answer agents and track usage from one screen.

[Install Vapor](https://vapor.town/#install) · [Read the docs](https://vapor.town/docs) · [Vapor on GitHub](https://github.com/vaportown/vapor) (source-available under [FSL-1.1-MIT](https://github.com/vaportown/vapor/blob/main/LICENSE))

When a subscription reaches its limit, Vapor can switch to another login in the same pane. [OpenCode](https://vapor.town/docs#opencode) runs separately with Ollama or OpenRouter.

- [Vapor Browser](https://vapor.town/browser) gives agents a separate browser on your Mac. Take over a tab to sign in, then [hand it back](https://vapor.town/docs/vapor-browser). [Browser source (FSL-1.1-MIT)](https://github.com/vaportown/vapor-browser)
- [Vapor Field](https://vapor.town/field) shares file reservations and decisions across Git worktrees. [Check who reserved a file](https://vapor.town/docs/field) with a build from the Vapor source.
- [Vapor Trail](https://vapor.town/trail) estimates [local session costs](https://vapor.town/docs/trail) at API rates. Run `vapor trail --help` to see the usage and forecast commands. [Trail source (MIT)](https://github.com/vaportown/vapor-trail)
- [Vapor Grid](https://vapor.town/grid) queues builds across terminals on an Apple silicon Mac. [Run Cargo or Swift tests on a second Mac](https://vapor.town/docs/grid) you trust over SSH. [Grid source (MIT)](https://github.com/vaportown/vapor-grid)
- [aicharts](https://aicharts.io/) compares model scores, cost, and reasoning effort. See how much work fits in a [coding subscription](https://aicharts.io/subscriptions). [Chart source (MIT)](https://github.com/vaportown/aicharts)

<details>
<summary>Try Vapor with a GitHub pull request</summary>

On an Apple silicon Mac or x86-64 or ARM64 Linux machine, the installer places the CLI and its helpers in `~/.local/bin` by default. [Check your setup with an agent](https://github.com/vaportown/vapor#ask-your-agent) or run these commands by hand.

```sh
(setup=$(curl -fsSL https://vapor.town/install.sh) && sh -c "${setup:?}" sh)
"$HOME/.local/bin/vapor" land --forges
```

The table shows GitHub and GitHub Enterprise Server. The landing checks column lists PR checks.

For a GitHub pull request, run `vapor land --no-merge` inside a Vapor session to watch checks without requesting a merge. Vapor uses `gh pr view` to find the pull request for your branch.

</details>

## Other apps and SDKs

- [tune.build](https://tune.build/) turns a prompt into an instrumental you can edit and export to Ableton Live.
- Add music, speech, or singing to a web app with the [TuneBuild SDK](https://tune.build/sdk). The [SDK source](https://github.com/vaportown/tunebuild) uses [MIT for music and FSL-1.1-MIT for the Voxel engine](https://github.com/vaportown/tunebuild/blob/main/LICENSE.md). [Try Voxel](https://tune.build/voxel) or [read its source](https://github.com/vaportown/voxel).
- [the.rip](https://the.rip/) lets you fly over Earth in a browser. Choose a drone, sleigh, or plane.
- Build [Hanzi](https://github.com/vaportown/hanzi) for iPhone or iPad to read Mandarin messages and review the words you save. [FSL-1.1-ALv2](https://github.com/vaportown/hanzi/blob/main/LICENSE)

## Open-source developer tools

| Project | What you can do |
| --- | --- |
| [Cumulus](https://github.com/vaportown/cumulus) | Find the docs to review when a file, a range of lines, or a JSON field changes. |
| [vapor-spec](https://github.com/vaportown/vapor-spec) | Trace a Vapor requirement to the code and tests that cite it. |
| [vlint](https://github.com/vaportown/vlint) | Check for clipped text, overlapping controls, and low contrast at different widths. |
| [Vapor Diagrams](https://github.com/vaportown/vapor-diagrams) | Generate light and dark SVG diagrams from JSON. |
| [Textmock Links](https://github.com/vaportown/textmock-links) | Turn one conversation into two editable [Textmock](https://textmock.com/) views, one for each speaker. |
| [Product skills](https://github.com/vaportown/product-skills) | Ask an agent to make message mockups or edit a video by its transcript in [VaporCut](https://vaporcut.com/). |

For web projects, build [accessible React interfaces](https://github.com/vaportown/ui), generate [sitemaps and feeds](https://github.com/vaportown/web-discovery), or add [PostHog analytics](https://github.com/vaportown/posthog).

<details>
<summary>Try Cumulus on a sample release</summary>

With Homebrew on Linux or an Apple silicon Mac, run the two commands below.

```sh
brew install vaportown/tap/cumulus
cumulus demo
```

Removing Linux from a sample release list flags two passages, one in the README and one in the install guide.

</details>

[Vapor blog](https://vapor.town/blog) · [Website source](https://github.com/vaportown/vaportown) · [Markdown for agents](https://vapor.town/llms-full.txt)
