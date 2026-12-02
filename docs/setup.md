# Running it in your agent

The instructions are the same for every agent: `AGENTS.md` at the root, playbooks beside it. This page covers how each agent finds them and how to give the agent hands: a browser, mail and a calendar.

The first run, the commands and an unattended daily run were tested in Claude Code and in Codex. Cursor, GitHub Copilot and Gemini CLI follow the same conventions and are set up here from their documentation.

Agent products change quickly. If a detail here no longer matches your version, the test is simple: open the folder, type `start`, and check that the agent greets you as Callback and asks for a language. If it does not, tell it: "Read AGENTS.md and follow it."

## Finding the instructions

| Agent | What happens |
|---|---|
| **Claude Code** | Reads `CLAUDE.md`, which contains one line importing `AGENTS.md` |
| **Codex** | Reads `AGENTS.md` from the repository root |
| **GitHub Copilot** | Reads `AGENTS.md`, and `.github/copilot-instructions.md` points to it. Use agent mode, not plain chat or inline completion |
| **Cursor** | Reads `AGENTS.md`. Use agent mode |
| **Gemini CLI** | `.gemini/settings.json` in this repository tells it to load `AGENTS.md` |
| **Others** | Most coding agents follow the AGENTS.md convention. If yours does not, ask it to read the file |

## Commands

Every command exists in three places with the same instructions, so each agent finds it where it looks:

| Agent | Where | How to run one |
|---|---|---|
| Claude Code, Cursor, GitHub Copilot | `.claude/skills/` | `/job-cv` |
| Codex and other Agent Skills readers | `.agents/skills/` | `$job-cv`, or pick it from `/skills` |
| Gemini CLI | `.gemini/commands/` | `/job-cv` |
| Anything else | the table in `AGENTS.md` | type `job-cv`, or say what you need |

The full list is in the [README](../README.md#commands). Typing `job-help` shows it in your language.

## Giving it a browser

This is the one connection worth five minutes before you start. With a browser the agent reads your LinkedIn profile and settings itself, searches job boards while logged in as you, sees "already applied" marks and fills forms. Without one it prepares everything and you copy, paste and click.

The agent drives **your own Chrome**, where you are already signed in. It never sees your passwords.

### Claude Code

1. Install the [Claude in Chrome](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) extension and sign it in to the same Claude account.
2. Start Claude Code with the browser on:

   ```bash
   claude --chrome
   ```

   Already in a session? Type `/exit` and start again with the command above.
3. To have it on every time, type `/chrome` and choose to enable it by default.

It needs a Claude plan (Pro, Max, Team or Enterprise) and sign-in with `/login`, not an API key. When the agent first opens a site, Chrome asks whether to allow it.

The repository's `.claude/settings.json` pre-approves the safe steps of a review (reading pages, the tools in `tools/`, `pdftotext`, `pdfinfo`, `pdffonts` and `pdftohtml -stdout`, read-only checks of installed add-ons, edits inside `my/`), so Claude Code does not stop to ask in the middle of one. Claude Code applies that list only after you have opened the folder once and accepted its trust prompt; in a folder never opened that way it ignores the list. See [privacy-and-safety.md](privacy-and-safety.md).

### Claude desktop app

The Code tab has a browser of its own next to the chat. Sign in to LinkedIn there once, or import the sign-in from your own browser through the pane's menu, choosing only linkedin.com. Claude in Chrome works in the app too, if you would rather it used your Chrome.

### Codex, Gemini CLI, GitHub Copilot, Cursor

These connect to your Chrome through Chrome DevTools MCP. It needs Chrome 144 or newer and Node.js.

1. In Chrome, open `chrome://inspect/#remote-debugging` and turn remote debugging on.
2. Add the server to your agent:

   | Agent | How |
   |---|---|
   | Codex | `codex mcp add chrome-devtools -- npx -y chrome-devtools-mcp@latest --autoConnect` |
   | Gemini CLI | add the JSON below under `mcpServers` in `~/.gemini/settings.json` |
   | Cursor | add the JSON below under `mcpServers` in `~/.cursor/mcp.json` |
   | GitHub Copilot in VS Code | run "MCP: Add Server" from the command palette, or add the JSON below under `servers` in your user `mcp.json` |

   ```json
   "chrome-devtools": {
     "command": "npx",
     "args": ["-y", "chrome-devtools-mcp@latest", "--autoConnect"]
   }
   ```
3. Restart the agent. When it connects, Chrome asks for permission: click **Allow**.

[Playwright MCP](https://github.com/microsoft/playwright-mcp) works as well. Connect it to your running Chrome (its browser extension mode) rather than letting it open a fresh browser, which has none of your sign-ins; its README has the current steps. Use version 0.0.78 or newer and keep `@latest` in the command rather than pinning an old one: up to 0.0.68 every page load and click put the whole page into the agent's context, and `browser_find` arrived in 0.0.78. On a large page a full snapshot can cost tens of thousands of tokens and a search a few hundred ([measured here](https://garyparker.dev/blog/playwright-mcp-vs-cli-tokens)).

Either way the agent gets everything in that Chrome profile, so use the profile you job-hunt with. This route was not tested end to end in every agent; if the format has changed in yours, follow its MCP documentation.

Whatever you use:

- You sign in to every site yourself.
- The agent works in one tab at a time, at reading speed.
- If a site shows a verification step or a warning, the agent stops and tells you.

Avoid tools that ask for your LinkedIn password or session cookie, and tools that call a job site's private interfaces. Both put your account at risk.

## Giving it mail and a calendar

With mail access the agent finds confirmations, rejections and recruiter messages, and drafts replies. With a calendar it books interviews with a preparation slot.

Connect them through your agent's own connectors or an MCP server for your mail provider. Read access is enough to start; the agent drafts and you send. It asks before sending anything in any case.

Without mail access, forward or paste what arrives.

## Python

The tools need Python 3.9 or newer and nothing else.

```bash
python3 --version
```

On Windows the command is usually `python` or `py`. If Python is missing, the agent keeps the tracker by hand in the same format, and the reports are unavailable until Python is installed.

On macOS, a Python installed from python.org may lack root certificates, which breaks `tools/scan.py` with a certificate error. The scanner falls back to `curl` automatically. To fix it properly, run the "Install Certificates" command in the Python folder under Applications.

## Chat apps without file access

A chat assistant that cannot read or write files can still coach you:

1. Create a project in the app.
2. Upload `AGENTS.md` and the files from `playbooks/`, `reference/` and `templates/` as project knowledge.
3. Start a chat with "start".

Limits: it cannot keep the tracker, run the reports or remember between chats beyond what the app itself stores. Ask it to give you the updated `state.md` at the end of each chat, and paste it in at the start of the next.

## Starting, resuming, switching

- **Start:** type `start`.
- **Resume:** type `continue`, or just say what you need. The agent reads `my/state.md` and picks up.
- **One task:** say it: "review my CV", "prepare me for an interview at Acme on Friday".
- **Switching agents:** the state is in files, so you can stop in one agent and continue in another. The new one reads `my/state.md` first.
- **Changing the language or the autonomy level:** tell it. It updates `my/state.md` and `my/profile.md`.

## Updating

```bash
git pull
```

Your data in `my/` is untouched by updates.
