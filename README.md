# ⚡ claude-commands

### 99 real, installable slash commands for [Claude Code](https://docs.anthropic.com/en/docs/claude-code).

[![Commands](https://img.shields.io/badge/commands-99-8957e5.svg)](COMMANDS.md)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

You've seen the "99 secret Claude commands" infographics floating around. They're not secret —
and they're not real commands either. They're just *prompt ideas*. **This repo turns them into
the real thing:** 99 actual [custom slash commands](https://docs.anthropic.com/en/docs/claude-code/slash-commands)
you can drop into Claude Code and use like `/eli10`, `/resumebullet`, `/tldr`.

```
/eli10 how does HTTPS work
/resumebullet built a data pipeline that cut report time
/tldr <paste a long doc>
/standup finished the auth refactor; today the API; blocked on staging creds
```

Every command is a tiny Markdown file with a prompt body — so you can read, edit, and fork any
of them. Full list in **[COMMANDS.md](COMMANDS.md)**. Not sure which to reach for? See
**[USAGE.md — when to use which command](USAGE.md)** (organized by the situation you're in).

---

## Install (30 seconds)
Claude Code reads custom commands from `~/.claude/commands/` (personal) or `.claude/commands/`
(per-project). To install all 99 personally:
```bash
git clone https://github.com/bhupendra05/claude-commands
cd claude-commands
./install.sh           # copies commands/*.md → ~/.claude/commands/
```
Just want the high-signal ones (career, writing, learning, meetings)?
```bash
./install.sh --curated     # ~40 commands
```
Or keep them grouped under a namespace (`/cc:eli10` instead of `/eli10`):
```bash
./install.sh --namespace cc
```
Then open Claude Code and type `/` — your new commands are there. To remove one, delete its
file from `~/.claude/commands/`.

## How it works
A Claude Code custom command is just a Markdown file. The filename is the command name; the body
is the prompt; `$ARGUMENTS` is replaced with whatever you type after the command. For example
`commands/eli10.md`:
```markdown
---
description: Explain like I'm ten.
argument-hint: [topic]
---
Explain the topic below like I'm a curious ten-year-old, using a vivid analogy.

$ARGUMENTS
```
That's the whole trick. Steal the pattern and write your own.

## What's inside
99 commands across 9 categories — see **[COMMANDS.md](COMMANDS.md)** for the full table:

📧 Email & Messages · ✍️ Write & Edit · 🤔 Think & Decide · 📚 Learn & Understand ·
🗂️ Plan & Organize · 💡 Brainstorm · 💼 Work & Career · 📣 Content & Social · 📝 Meetings & Notes

## Make your own
Add a file to `commands/`, re-run `python scripts/generate.py` if you want to regenerate the
catalog, and `./install.sh` again. PRs with new commands welcome.

## About
Built and maintained by **Bhupendra Tale**. Every command, prompt body, the generator, and the
installer in this repo are original work. "99-command" cheat-sheets circulate widely across the
AI community as infographics — this is the open-source, *actually-runnable* take on that idea,
yours to edit and extend.

MIT © Bhupendra Tale
