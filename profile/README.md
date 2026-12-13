<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://vapor.town/brand/vapor-mark-dark.svg">
  <img src="https://vapor.town/brand/vapor-mark-light.svg" alt="Vapor" width="72" height="72">
</picture>

# Vapor

Run Claude Code, Codex, and Antigravity across your subscriptions on macOS or Linux. When Claude Code or Codex hits a quota limit, Vapor can switch subscriptions and start a fresh session in the same terminal.

## See which forges support your workflow

On an Apple silicon Mac or x86-64 or ARM64 Linux machine, the installer places the CLI and its helpers in `~/.local/bin` by default.

```sh
curl -fsSL https://raw.githubusercontent.com/vaportown/vapor/main/scripts/install.sh | sh
"$HOME/.local/bin/vapor" land --forges
```

The table shows which hosts support discovery, checks, merge, and recall. For AWS CodeCommit, the checks column covers approval rules. Look up build results in your CI service.

For a GitHub pull request, run `vapor land --no-merge` inside a Vapor session to watch checks without requesting a merge. Vapor uses `gh pr view` to find the pull request for your branch.

[Download the Mac app](https://vapor.town/download) · [Read the CLI guide](https://vapor.town/docs) · [Check the Vapor license](https://github.com/vaportown/vapor/blob/main/LICENSE)

## Developer tools

[Choose a check for your pull request](https://vapor.town/developers) or start with the Cumulus demo.

With Homebrew on Linux or an Apple silicon Mac, run the two commands below.

```sh
brew install vaportown/tap/cumulus
cumulus demo
```

Removing Linux from a sample release list flags two passages, one in the README and one in the install guide.

| What changed | Tool | What to inspect |
| --- | --- | --- |
| A product claim or its source | [Cumulus](https://vapor.town/cumulus) · [Source](https://github.com/vaportown/cumulus) | Find the passages that depend on a file, a range of lines, or a JSON field. |
| A requirement or term | [vapor-spec](https://github.com/vaportown/vapor-spec) | Follow a rule from the shared glossary and behavior specs to code and tests. |
| A rendered page | [vlint](https://vapor.town/vlint) · [Source](https://github.com/vaportown/vlint) | Check for clipped text, overlapping controls, and low contrast at different widths. |

## Vapor projects

| Project | What you can do |
| --- | --- |
| [Vapor](https://github.com/vaportown/vapor) | Run sessions, group work into Missions, and follow pull requests from the terminal. |
| [Vapor for Mac](https://github.com/vaportown/vapor-mac) | Check remaining quota from the [menu bar](https://vapor.town/app). Launch sessions there with Rex. |
| [Vapor Browser](https://github.com/vaportown/vapor-browser) | Use separate [WebKit profiles](https://vapor.town/browser) and hand a sign-in back to a person. |
| [Vapor Forum](https://github.com/vaportown/vapor-forum) | Share [project threads](https://vapor.town/forum), questions, and decisions across sessions. |
| [Vapor Trail](https://github.com/vaportown/vapor-trail) | Run `vapor trail --help` to explore local session costs and quota forecasts with the bundled CLI. |
| [Vapor Music](https://github.com/vaportown/vapor-music) | Write a score as text and [play it in a browser](https://vapor.town/music). |
| [Vapor UI](https://github.com/vaportown/vapor-ui) | Share [color and typography](https://vapor.town/vocab) across apps. |
| [Vapor Diagrams](https://github.com/vaportown/vapor-diagrams) | Generate SVG diagrams from JSON. |
| [Vapor Content](https://github.com/vaportown/vapor-content) | Build engineering videos with Remotion and WebGL. |
| [vapor.town](https://github.com/vaportown/vaportown) | Read the [engineering blog](https://vapor.town/blog) and explore the [interactive tools](https://vapor.town/tools). |

[Vision](https://vapor.town/vision) · [Buildlog](https://vapor.town/buildlog) · [Comparisons](https://vapor.town/compare) · [Markdown for agents](https://vapor.town/llms-full.txt)
