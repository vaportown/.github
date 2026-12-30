# CLI, menu bar, and native control style

This guide sets how every `vaportown` and studio CLI, daemon, and Rex-native macOS app reads and behaves. [`STYLE.md`](STYLE.md) and [`WRITING.md`](WRITING.md) govern sentence craft; this guide sets stream rules, line budgets, exit codes, symbols, JSON envelopes, permission notices, and native UI microcopy.

The file retains the name `CLI_MENU_STYLE.md` so links across repositories remain stable:

- **Headless CLI tools** expose inspection and control through `<tool> doctor --json`, `<tool> tui`, and explicit subcommands.
- **Native Vapor macOS apps** (`Vapor.app`, `Vapor Browser`, `Vapor Music`) pair `vapor`, `vapord`, and `vapor-browser` with **Rex-native** menu bar panels, `VaporSmoothScrollView`, and `VaporOverlayCoordinator`. Vapor macOS apps never use stock Aqua `NSMenu`, `NSPopover`, `Picker`, `NSPopUpButton`, or `.contextMenu` controls for in-app chrome.

For tools built on the `desktop-foundation` verb registry, its schema files (`contract/error-codes.json`, `contract/envelope.schema.json`) validate wire envelopes, exit codes, operation classes, and the human gate. This guide governs every human-readable string, layout budget, and native UI label.

## Who is reading

Every CLI decides who is reading before printing a byte, in this precedence order:

1. `VAPOR_AUDIENCE` or `HRANESS_AUDIENCE` set to `human`, `agent`, or `quiet` (`off` maps to `quiet`).
2. `agent` when any of `AI_AGENT`, `CLAUDECODE`, `CODEX_SANDBOX`, `CODEX_SANDBOX_NETWORK_DISABLED`, `CURSOR_AGENT`, or `GEMINI_CLI` is set to a non-empty value. Only these exact session variables count; user config paths such as `CODEX_HOME` do not switch output into agent mode.
3. `human` when `stderr` is an interactive TTY.
4. `quiet` otherwise (cron jobs, pipes without a TTY, background hooks).

`--json` always emits machine-readable JSON on `stdout`. Tools on the shared verb registry also default to JSON when an agent environment is detected without `--json`; scripts and agents should still pass `--json` explicitly. `quiet` emits plain text with zero ANSI color, zero spinners, zero `Next:` hints, and zero interactive prompts.

Audience detection selects output format and phrasing only. It never bypasses [decisions a person owns (`C5`)](#c5-decisions-a-person-owns).

## Command-line tools

### D1. Streams and exit codes

- Primary command results write to `stdout`. Errors, warnings, progress lines, permission notices, prompts, and `Next:` hints write to `stderr`.
- `--json` writes one single-line JSON object to `stdout` (or JSON Lines for streaming commands like `logs --follow --json`), with nothing decorative on `stderr`.
- Every CLI uses the same exit code table:

| Exit | Meaning | Standard error codes |
| --- | --- | --- |
| `0` | Success | none |
| `1` | Operational failure | `not-found`, `permission-denied`, `unsupported-platform`, `internal`, plus product-prefixed codes (`vapor.quota-exhausted`) |
| `2` | Usage error: malformed argv, unknown command, unknown flag, or missing required argument | `usage` |
| `3` | Human decision required or declined; zero state changed | `human-required`, `gate-failed`, `gate-expired` |
| `4` | Owner daemon (`vapord` or app helper) is not running and could not be started | `owner-unavailable` |
| `5` | Concurrency or freshness conflict: duplicate daemon, stale `--epoch`, stale `--expected-revision`, or digest mismatch; zero state changed | `control-already-running`, `conflict`, `digest-mismatch`, `stale-epoch` |
| `130` | Interrupted via `SIGINT` (`Ctrl-C`) | none |

- Product-specific error codes carry the binary prefix (`vapor.harness-held`, `vapor-browser.webauthn-unsupported`) and exit `1` unless they represent a freshness conflict (`5`) or human gate (`3`).

### D2. Running with no arguments (`<= 25` lines)

Bare invocation prints at most 25 lines of 80 columns to `stdout` and exits `0`. Interactive wrappers may attach on a TTY, falling back to this screen without a TTY:

```text
Vapor routes Claude Code, Codex, and Antigravity sessions across your harnesses.

Start here
  vapor daemon install       Install and start the local pool daemon
  vapor harness import       Add harnesses from signed-in provider logins
  vapor tui                  Watch live sessions and quota resets

Everyday
  vapor claude               Start a routed Claude Code session
  vapor harness hold <id>    Hold routing to a harness

All commands: vapor --help · Topics: vapor help <topic>
vapor 0.8.0
```

- Line 1 states what the tool does in one sentence from its canonical messaging record ([`MESSAGING.md`](MESSAGING.md)).
- `Start here` lists 3 to 5 commands in first-run order, followed by at most one `Everyday` group.
- Include zero promotional banners, maintainer notes, or internal protocol jargon. Every line counts toward the 25-line ceiling.

### D3. Help (`<= 60` lines)

- `-h`, `--help`, and `help` write grouped help to `stdout` and exit `0`.
- Root `--help` stays within **60 lines**: `Usage:`, `Start here`, grouped one-line command summaries, global `Options` (`-h, --help`, `-V, --version`, `--json`), and at most one quiet footer line.
- Move maintainer, internal IPC, and low-level diagnostic verbs to `<tool> help advanced` so they keep working without crowding root `--help`.
- `<tool> <cmd> --help`, `<tool> <cmd> -h`, and `<tool> help <cmd>` print identical subcommand help to `stdout` and exit `0` without mutating state or triggering prompts:

```text
Usage: vapor-browser click <tab-id> (<ref> --epoch <n> | --xy <x> <y>)

Click an interactive element from the current snapshot epoch.

Options
  --epoch <n>   Snapshot epoch returned by `vapor-browser snapshot`
  --url <url>   Daemon base URL (default: http://127.0.0.1:7846)

Example
  vapor-browser click tab_1 @e4 --epoch 3
```

- Write every option and command description in sentence case without trailing periods on short phrases.
- Ban leaked governance vocabulary ([`STYLE.md`](STYLE.md#write-for-the-reader-not-the-build)) from help text and errors; use exact developer nouns (`harness`, `session`, `snapshot epoch`, `endpoint`).

### D4. Version

`--version` and `-V` print `<binary> <semver>` (`vapor 0.8.0`) to `stdout` and exit `0`. Reserve `-v` for `--verbose` whenever a tool has verbose output. With `--json`, print `{"name":"vapor","version":"0.8.0"}`.

### D5. Two-line error contract

Human-mode errors print exactly two lines on `stderr` by default:

```text
✗ Snapshot epoch 2 is stale for tab_1: page navigated to epoch 3.
→ vapor-browser snapshot tab_1
```

- **Line 1:** `✗ <What failed>: <why>.` State the failed object and concrete cause in one sentence, with zero blame, zero exclamation marks, and zero "Oops".
- **Line 2:** `→ <Exact recovery command>` with concrete arguments filled in from the user's invocation so they can copy and run it immediately.
- Never dump raw Rust panics, Swift/Node stack traces, full `--help` walls, or JSON blobs in human mode. Passing `--debug` (or `VAPOR_DEBUG=1` / `HRANESS_DEBUG=1`) appends the structured error code and stack trace below Line 2.
- Usage errors suggest the closest valid command or flag and exit `2`:
  ```text
  ✗ Unknown command "docotr". Did you mean "doctor"?
  → vapor --help
  ```
- Missing required arguments point directly to the subcommand's help (`→ vapor-browser click --help`) and exit `2`.

### D6. Symbols, color, and terminal hygiene

| Symbol | Meaning | ANSI color | ASCII fallback |
| --- | --- | --- | --- |
| `✓` | Completed, healthy | green | `OK` |
| `✗` | Failed | red | `FAIL` |
| `⚠` | Needs attention (plain U+26A0, no U+FE0F) | yellow | `WARN` |
| `→` | Exact next command | dim | `->` |
| `●` | Running, active, connected | green | `*` |
| `○` | Idle, held, off | none | `o` |
| `–` | Skipped (U+2013) | dim | `-` |
| `↻` | In-flight operation (`> 2` s) | none | `...` |
| `🔐` | macOS permission notice only | none | `NOTE` |

- Color the leading symbol only, never the prose sentence.
- Emit ANSI color only when the target stream is a TTY, `TERM` is not `dumb`, and `NO_COLOR` is unset or empty. `FORCE_COLOR=1` overrides TTY detection; `NO_COLOR=1` strips ANSI sequences while keeping Unicode symbols.
- Switch to the ASCII fallback column when `TERM=dumb`, when locale variables (`LC_ALL`, `LC_CTYPE`, `LANG`) lack `UTF-8`, or when `VAPOR_ASCII=1` / `HRANESS_ASCII=1`.
- On non-TTY streams, disable spinners, cursor-up redraws, and interactive stdin waits; fail fast with exit code `2` or `3` and the exact `→` command.
- Operations over 2 seconds on a TTY show one transient `stderr` line (`↻ Downloading helper (3.4 MB)…`), replaced by the final `✓` or `✗` line.

### D7. Confirmations and `doctor` checks

Mutations print one past-tense `✓` confirmation and at most one `Next:` line on `stderr` in human mode:

```text
✓ Held routing to acct_work. Active session s_14 will finish its turn.
Next: vapor harness unhold acct_work
```

Health checks (`doctor` and verb-registry `status`) show live state with `●` / `○` and per-check `✓` / `⚠` / `✗` / `–` lines. End with a one-line count and a single `→` command when action is needed:

```text
● Daemon running (vapord 0.8.0 at http://127.0.0.1:7845)
✓ 2 harnesses ready (claude-personal, codex-team)
⚠ codex-work held: 5-hour quota resets in 44m
– Linux container check (skipped on macOS)

1 warning.
→ vapor doctor --json
```

### D8. Pipes and interrupts

- `<cli> --help | head -n 1` must exit `0` silently with zero broken-pipe panic or traceback. Restore default `SIGPIPE` handling at the top of `main` in Rust/Swift or catch `EPIPE` on `stdout` in Node/Bun.
- `Ctrl-C` (`SIGINT`) restores raw terminal state, cleans up child leases or temporary sockets, prints at most `✗ Stopped.` to `stderr`, and exits `130`. Inside an interactive `tui`, `q`, `Esc`, and `Ctrl-C` restore the terminal and exit `0`.

### D9. Golden CLI tests

Keep snapshot tests for every CLI surface:

- bare invocation (`<= 25` lines, `<= 80` cols), root `--help` (`<= 60` lines), one `<cmd> --help` per command group, and `--version`;
- `NO_COLOR=1`, `TERM=dumb`, piped `stdout`, and `--help | head -n 1`;
- one error per exit code (`1`, `2`, `3`, `4`, `5`), `--json` schema validation, and macOS permission notices.

## Shared `desktop-foundation` verb-registry commands

Tools built on the `desktop-foundation` verb registry expose a shared set of inspection and control verbs. Standalone Rust and Swift binaries (`vapor`, `vapor-browser`) keep their own daemon verbs (`vapor daemon install`, `vapor-browser serve`) while following the stream, exit-code, and `doctor --json` contracts above.

### C1. Standard verbs on `desktop-foundation` tools

```text
<p> status            [--json]                          read     live health summary; matches tui --json
<p> commands          --json                            read     verb descriptors, operation classes, schemas
<p> tui               [--snapshot | --json] [--width N] read     live terminal monitor or plain-text snapshot
<p> doctor            [--json]                          read     daemon, endpoint, Keychain, permissions, login items
<p> control serve     [--foreground]                    operate  runs the background owner daemon
<p> control status    [--json]                          read     probes owner endpoint without sending signals
<p> control stop      [--json]                          operate  requests shutdown over the owner endpoint
<p> control install | uninstall [--json]                decide   configures or removes opt-in macOS login item
```

### C2. Operation classes

Every registered verb declares one operation class:

| Class | Scope | Human gate |
| --- | --- | --- |
| `read` | Inspects state without mutating disk, Keychain, or processes. | none |
| `operate` | Performs safe operational mutations an authorized agent may trigger: hold, stop, close tab, deny request, tighten scope. | none |
| `decide` | Executes decisions reserved for the user: loosen permissions, approve external spend/send, install persistent login items. | required |

### C3. Terminal monitor (`tui`)

- Interactive `tui` uses a single consistent footer: `Tab next · Shift-Tab back · r reload · q quit`.
- With `--snapshot` or non-TTY `stdout`, print each panel once at 80 columns (or `--width N`) prefixed by `== <Panel title> ==` and exit `0`.
- Sanitize control bytes and OSC/CSI escape sequences from untrusted session titles or page text before rendering, and measure column widths by Unicode display width.

### C4. Machine-readable JSON envelope

Commands on the shared envelope schema write one single-line JSON object:

```json
{"ok":true,"schema":"vapor.doctor/1","generatedAt":"2026-12-06T00:00:00.000Z","data":{"daemon":"running","harnesses":3}}
{"ok":false,"schema":"vapor.error/1","generatedAt":"2026-12-06T00:00:00.000Z","error":{"code":"stale-epoch","message":"Snapshot epoch 2 is stale for tab_1.","next":[{"command":"vapor-browser snapshot tab_1","why":"Capture the current DOM epoch before clicking.","audience":"agent"}]}}
```

### C5. Decisions a person owns

A `decide` command reads a one-time token directly from `/dev/tty` within 120 seconds, or hands off to an interactive prompt (`vapor-browser login <profile> <url> --message "..."`). Without a foreground TTY, it changes nothing, exits `3` (`human-required`), and returns the exact command for the user to run. Describe this check as protection against accidental or prompt-injected agent execution, not a kernel boundary against same-UID local binaries.

## Native macOS menu bar and Rex window copy

In Vapor macOS apps (`Vapor.app`, `Vapor Browser`, `Vapor Music`), every control uses custom **Rex-native** GPU-composited views (`wantsLayer = true`, `VaporSmoothScrollView` at 120 Hz, `VaporMenuTrigger`, `VaporOverlayCoordinator`). Stock Aqua controls (`NSMenu`, `NSPopover`, `Picker`, `NSPopUpButton`, `.contextMenu`) are never used for in-app chrome.

Apply rules `M1` through `M5` to every native UI string:

### M1. Menu bar header and quiet readiness

- **Lead with live operational state in `<= 40` characters:** write `Running · 2 active sessions`, `Held · resets in 44m`, or `Daemon stopped`. Never waste the top row of a menu bar panel on a marketing tagline or version advertisement.
- **Keep healthy readiness quiet.** Do not display green "Everything is working" banners or decorative badges. Surface inline status rows only for active runs, approaching quota ceilings, pending handoffs, or actionable warnings.
- **Use tabular numerals (`monospacedDigit`) for timers and counts.** Write `resets in 44m`, `12s ago`, `0 active sessions`, `1 active session`, and `2 active sessions` without jitter.

### M2. Rex menu items, triggers, and shortcuts

- **Author new items in sentence case, 1 to 4 words, `Verb + noun`:** `Hold harness`, `Open session log`, `New isolated tab`, `Check for updates…`, `Quit Vapor`. When referencing an existing shipped control or System Settings pane in docs, quote its exact on-screen capitalization (`Open VaporBrowser`, `Claim Reset`, `Privacy & Security`).
- **Ellipsis (`…`, U+2026) discipline:** Append `…` if and only if selecting the item opens a secondary sheet, modal, or text-entry overlay before taking effect (`Remove harness…`, `Export diagnostics…`). Omit `…` on actions that execute immediately or focus a window (`Open VaporBrowser`, `Hold routing`).
- **Keyboard shortcuts:** Align glyphs flush right in standard Apple modifier order (`⌃` Control, `⌥` Option, `⇧` Shift, `⌘` Command: `⌥⌘Space`, `⌘,`, `⌘Q`). Omit plus signs in macOS chrome.

### M3. Selectors, toggles, and mode descriptions

- **Name toggles by the behavior they govern**, never with `Enable` or `Disable`: write `Switch harness at usage limit` or `Launch Vapor at login`. Use immediate Rex toggle controls when the change applies live without a Save button, and checkboxes only inside multi-field forms submitted together.
- **Hold the technical precision floor in helper subtext (`<= 70` chars):** When a Rex selector offers routing or profile modes (`Auto`, `Pinned`, `Ephemeral`), write crisp developer English:
  - Write `Infers the repository from your prompt` (never `Works out the project`).
  - Write `Holds routing until the 5-hour window resets` (never `Keeps Vapor off it`).
  - Write `Discards cookies, cache, and storage when the tab closes` (never `Fresh throwaway mode`).

### M4. Confirmations, human handoffs, and empty states

- **Destructive confirmations repeat the exact verb and object** on the primary button (`Remove work@acme.com`, `Delete profile staging`, never `OK`, `Confirm`, or `Yes`), paired with `Cancel`. State in one sentence what data stays untouched (`Local transcripts stay on disk`).
- **Browser login handoffs** (`vapor-browser login` / `show --wait`) show one `--message` sentence naming the needed step. Never ask an agent to enter passwords, payment cards, or CAPTCHAs.
- **Empty states** fit in two elements: one literal sentence naming what is missing (`No harnesses yet.`) and one primary Rex button (`Add harness`).

### M5. Native UI and CLI vocabulary parity

Every noun and state shown in `Vapor.app` or `Vapor Browser` matches the corresponding CLI (`vapor`, `vapor-browser`):

| Concept | Canonical UI & CLI noun | Avoid |
| --- | --- | --- |
| AI subscription set up on this machine | `harness` | *account, profile, connection, credential lane, tenant, seat* |
| Login at the provider that a harness uses | `account` | *harness, credential, identity* |
| Conversation with a harness | `session` | *task, run lease, organism, worker lane* |
| Browser cookie/storage container | `profile` | *context jar, persona, sandbox* |
| Numbered DOM interaction state | `snapshot` (`--epoch`) | *surface projection, clickable list* |
| Rate-limit cooldown | `quota reset` (`resets in 44m`) | *settlement window, comes back in 44m* |

## macOS permission notices

Before triggering a macOS privacy or Keychain prompt from CLI or helper UI, state what macOS will ask and why. After a denial, name the exact System Settings pane and recovery step.

### Before the prompt

```text
🔐 macOS will ask to let Vapor read its Keychain item.
   OAuth tokens stay in your Mac Keychain. Enter your Mac password if asked, then choose Always Allow.
   Press Enter to continue · s to skip
```

When the user must toggle a Privacy & Security switch manually:

```text
🔐 VaporCut needs Screen Recording to capture your selected window.
   macOS doesn't prompt automatically. Turn on VaporCut in System Settings › Privacy & Security › Screen Recording.
   Press Enter to open Settings · s to skip
```

When macOS displays a passive login-item banner:

```text
🔐 macOS will show a notice that Vapor can open at login.
   vapord starts in the background when you log in. Turn this off any time in System Settings › General › Login Items.
```

### After a denial

```text
✗ Vapor couldn't control Rex: macOS Automation access is off.
  Turn on Rex under Vapor in System Settings › Privacy & Security › Automation.
→ vapor doctor · press o to open Settings
```

- Show `press o to open Settings` only when both `stdin` and `stderr` are interactive TTYs.
- In agent mode, emit one structured JSON line on `stderr`: `{"type":"permission-notice","product":"vapor","kind":"keychain","message":"..."}`. In `quiet` mode, emit nothing interactive and exit with the appropriate error code.
