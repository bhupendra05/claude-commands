"""Generate the Claude Code command files (commands/*.md) and the catalog (COMMANDS.md).

Each command becomes a real Claude Code custom slash command: a Markdown file with frontmatter
(`description`, `argument-hint`) and a prompt body that uses `$ARGUMENTS`. Run:  python scripts/generate.py
"""
from __future__ import annotations

import os

# (category, name, argument-hint, description, body)
COMMANDS = [
    # ── Email & Messages ─────────────────────────────────────────────────────
    ("Email & Messages", "decline", "[paste the email]", "Write a polite, graceful refusal.",
     "Write a polite, professional refusal in response to the message below. Be warm and brief, decline clearly without over-apologizing, and keep the relationship intact.\n\n$ARGUMENTS"),
    ("Email & Messages", "shorten", "[paste the email]", "Cut an email to half its length.",
     "Cut the email below to about half its length while keeping every key point and a natural tone.\n\n$ARGUMENTS"),
    ("Email & Messages", "warmer", "[paste the email]", "Make an email less stiff.",
     "Rewrite the email below to sound warmer and more human, without losing professionalism.\n\n$ARGUMENTS"),
    ("Email & Messages", "followup", "[topic]", "Nudge for an unanswered email.",
     "Write a short, friendly follow-up nudge for an unanswered email about: $ARGUMENTS. Keep it light and easy to reply to."),
    ("Email & Messages", "sayno", "[the request]", "A 'no' that protects the relationship.",
     "Help me say no to the request below in a way that protects the relationship. Be kind, honest, and firm.\n\n$ARGUMENTS"),
    ("Email & Messages", "bullets2email", "[bullet points]", "Turn bullets into a clean email.",
     "Turn the bullet points below into a clean, well-structured email with a clear ask.\n\n$ARGUMENTS"),
    ("Email & Messages", "thanks", "[person + reason]", "Short, sincere thank-you.",
     "Write a short, sincere thank-you message. Details: $ARGUMENTS. Warm and specific, not over-the-top."),
    ("Email & Messages", "confident", "[paste the email]", "Strip hedging and apology.",
     "Rewrite the email below to sound confident: strip hedging, filler, and unnecessary apologies while staying polite.\n\n$ARGUMENTS"),
    ("Email & Messages", "ooo", "[dates + backup]", "Out-of-office auto-reply.",
     "Write a clear, friendly out-of-office auto-reply. Dates and backup contact: $ARGUMENTS."),
    ("Email & Messages", "hardmsg", "[person + topic]", "A hard message, said respectfully.",
     "Help me deliver a hard message respectfully. Context: $ARGUMENTS. Be direct and empathetic, and make next steps clear."),
    ("Email & Messages", "intro", "[person A + person B + context]", "Double opt-in intro email.",
     "Write a double opt-in introduction email connecting two people. Details: $ARGUMENTS."),
    # ── Write & Edit ─────────────────────────────────────────────────────────
    ("Write & Edit", "proof", "[text]", "Fix typos and grammar.",
     "Proofread the text below and fix typos, grammar, and punctuation. Return the corrected version, then list what changed.\n\n$ARGUMENTS"),
    ("Write & Edit", "rewrite5", "[sentence]", "Five rewrites of a sentence.",
     "Rewrite the sentence below five different ways, each with a slightly different angle or tone.\n\n$ARGUMENTS"),
    ("Write & Edit", "cuthalf", "[text]", "Cut length in half.",
     "Cut the text below to roughly half its length while keeping the meaning and impact.\n\n$ARGUMENTS"),
    ("Write & Edit", "openers", "[text]", "Three stronger opening lines.",
     "Give me three stronger opening lines for the text below.\n\n$ARGUMENTS"),
    ("Write & Edit", "filler", "[text]", "Flag weak words.",
     "Flag the weak words, filler, and hedging in the text below, and suggest tighter replacements.\n\n$ARGUMENTS"),
    ("Write & Edit", "active", "[text]", "Passive to active voice.",
     "Rewrite the text below from passive to active voice.\n\n$ARGUMENTS"),
    ("Write & Edit", "human", "[text]", "Make AI-sounding text natural.",
     "Rewrite the text below so it reads naturally and human, removing any 'AI-sounding' phrasing.\n\n$ARGUMENTS"),
    ("Write & Edit", "examples", "[text]", "Add concrete examples.",
     "Improve the text below by adding concrete, illustrative examples where they help.\n\n$ARGUMENTS"),
    ("Write & Edit", "simplify", "[text]", "Rewrite at a 12-year-old level.",
     "Rewrite the text below so a sharp 12-year-old could understand it, without dumbing down the substance.\n\n$ARGUMENTS"),
    ("Write & Edit", "titles", "[text]", "Title options.",
     "Give me ten title options for the text or topic below, ranging from plain to punchy.\n\n$ARGUMENTS"),
    ("Write & Edit", "tone", "[text + vibe]", "Rewrite in a chosen tone.",
     "Rewrite the text in the requested tone. Input is 'text + vibe': $ARGUMENTS."),
    # ── Think & Decide ───────────────────────────────────────────────────────
    ("Think & Decide", "choose", "[A vs B]", "Weigh options and recommend.",
     "Help me choose between the options below. Weigh them against what matters, then give a clear recommendation. Options: $ARGUMENTS."),
    ("Think & Decide", "realpc", "[decision]", "Honest pros and cons.",
     "Give me an honest pros-and-cons list for this decision, then your take: $ARGUMENTS."),
    ("Think & Decide", "blindspot", "[situation]", "Surface what you're missing.",
     "Surface the blind spots and things I might be missing in this situation: $ARGUMENTS."),
    ("Think & Decide", "steelman", "[view]", "Strongest version of the other side.",
     "Steelman the view below as strongly and fairly as possible, then note what it gets right.\n\n$ARGUMENTS"),
    ("Think & Decide", "devil", "[idea]", "Devil's advocate.",
     "Play devil's advocate against the idea below and push hard on its weak points.\n\n$ARGUMENTS"),
    ("Think & Decide", "skeptic", "[plan]", "A skeptic's questions.",
     "Ask the sharp, skeptical questions a smart critic would ask about this plan: $ARGUMENTS."),
    ("Think & Decide", "steps", "[problem]", "Reason one step at a time.",
     "Walk through the problem below one step at a time, thinking out loud, then give the answer.\n\n$ARGUMENTS"),
    ("Think & Decide", "ripple", "[decision]", "Map second-order effects.",
     "Map the second- and third-order consequences of this decision: $ARGUMENTS."),
    ("Think & Decide", "premortem", "[plan]", "How it might fail.",
     "Run a pre-mortem on the plan below: assume it failed in six months, explain the most likely reasons, then how to prevent each.\n\n$ARGUMENTS"),
    ("Think & Decide", "mintest", "[project]", "Smallest version to test.",
     "Design the smallest version of this project I could test in a week to learn the most: $ARGUMENTS."),
    # ── Learn & Understand ───────────────────────────────────────────────────
    ("Learn & Understand", "eli10", "[topic]", "Explain like I'm ten.",
     "Explain the topic below like I'm a curious ten-year-old, using simple language and a vivid analogy.\n\n$ARGUMENTS"),
    ("Learn & Understand", "primer", "[topic]", "Quick crash course.",
     "Give me a quick crash course on the topic below: the essentials, in a clear, structured primer.\n\n$ARGUMENTS"),
    ("Learn & Understand", "myths", "[topic]", "Common misconceptions.",
     "List the most common myths and misconceptions about the topic below, and correct each one.\n\n$ARGUMENTS"),
    ("Learn & Understand", "analogy", "[concept]", "Real-world analogy.",
     "Explain the concept below with a clear, memorable real-world analogy.\n\n$ARGUMENTS"),
    ("Learn & Understand", "quiz", "[topic]", "Five questions to test me.",
     "Quiz me with five questions on the topic below, then wait for my answers before giving feedback.\n\n$ARGUMENTS"),
    ("Learn & Understand", "compare", "[A vs B]", "Differences and when to use each.",
     "Compare the two things below: key differences, when to use each, and a short summary table. Input 'A vs B': $ARGUMENTS."),
    ("Learn & Understand", "prereq", "[topic]", "What to know first.",
     "What should I understand BEFORE learning the topic below? List the prerequisites in order.\n\n$ARGUMENTS"),
    ("Learn & Understand", "sum3", "[text]", "Three-bullet summary.",
     "Summarize the text below in exactly three bullet points.\n\n$ARGUMENTS"),
    ("Learn & Understand", "glossary", "[topic]", "Define the key terms.",
     "Define the key terms someone needs to know for the topic below, in plain language.\n\n$ARGUMENTS"),
    ("Learn & Understand", "askbetter", "[topic]", "Better questions to ask.",
     "What are the better, sharper questions I should be asking about the topic below?\n\n$ARGUMENTS"),
    ("Learn & Understand", "mentalmodel", "[topic]", "The one model that unlocks it.",
     "Give me the single most useful mental model for understanding the topic below, and how to apply it.\n\n$ARGUMENTS"),
    # ── Plan & Organize ──────────────────────────────────────────────────────
    ("Plan & Organize", "week", "[priorities]", "Plan your week.",
     "Help me plan my week around these priorities, with a sensible day-by-day layout. Priorities: $ARGUMENTS."),
    ("Plan & Organize", "milestones", "[goal + deadline]", "Weekly checkpoints to a goal.",
     "Break this goal into weekly milestones up to the deadline, with a checkpoint for each. Goal + deadline: $ARGUMENTS."),
    ("Plan & Organize", "pack", "[trip]", "Packing list.",
     "Make a packing list for this trip: $ARGUMENTS. Group by category and include the easy-to-forget items."),
    ("Plan & Organize", "schedule", "[event + duration]", "Timed schedule.",
     "Build a timed, realistic schedule for this event and duration: $ARGUMENTS."),
    ("Plan & Organize", "routine", "[goal]", "Daily routine.",
     "Design a realistic daily routine to support this goal: $ARGUMENTS."),
    ("Plan & Organize", "prioritize", "[list]", "Reorder a messy to-do list.",
     "Reorder this messy to-do list by impact and urgency, and flag anything I can drop or delegate.\n\n$ARGUMENTS"),
    ("Plan & Organize", "meals", "[ingredients/constraints]", "A week of dinners.",
     "Plan a week of dinners given these ingredients/constraints: $ARGUMENTS. Include a short shopping list."),
    ("Plan & Organize", "agenda", "[topic + duration]", "Meeting agenda.",
     "Write a focused meeting agenda for this topic and time budget: $ARGUMENTS."),
    ("Plan & Organize", "preptime", "[event + time available]", "Prep plan within the deadline.",
     "I have limited time to prepare. Given the event and time available ($ARGUMENTS), give me a prioritized prep plan that fits."),
    ("Plan & Organize", "order", "[tasks]", "Sequence tasks.",
     "Sequence these tasks into the most efficient order, noting any dependencies.\n\n$ARGUMENTS"),
    ("Plan & Organize", "checklist", "[task]", "Step-by-step checklist.",
     "Turn this task into a clear, step-by-step checklist I can run: $ARGUMENTS."),
    # ── Brainstorm ───────────────────────────────────────────────────────────
    ("Brainstorm", "ideas20", "[topic]", "Twenty ideas.",
     "Give me twenty varied ideas for the topic below — obvious, clever, and a few wild ones.\n\n$ARGUMENTS"),
    ("Brainstorm", "gifts", "[person + occasion + budget]", "Gift ideas.",
     "Suggest thoughtful gift ideas for this person, occasion, and budget: $ARGUMENTS."),
    ("Brainstorm", "names", "[thing + vibe]", "Name ideas.",
     "Brainstorm name ideas for the thing and vibe below.\n\n$ARGUMENTS"),
    ("Brainstorm", "unusual", "[problem]", "Ten unconventional approaches.",
     "Give me ten unconventional, non-obvious approaches to the problem below.\n\n$ARGUMENTS"),
    ("Brainstorm", "angle", "[topic]", "An overlooked angle.",
     "What's an overlooked angle on the topic below that most people miss?\n\n$ARGUMENTS"),
    ("Brainstorm", "combine", "[A + B]", "Mash two things into ideas.",
     "Mash these two things into five new ideas. Input 'A + B': $ARGUMENTS."),
    ("Brainstorm", "metaphor", "[concept]", "A fresh metaphor.",
     "Give me a fresh metaphor that captures the concept below.\n\n$ARGUMENTS"),
    ("Brainstorm", "starters", "[topic]", "Non-boring conversation openers.",
     "Give me non-boring conversation starters for the context below.\n\n$ARGUMENTS"),
    ("Brainstorm", "journal10", "[theme]", "Ten journal prompts.",
     "Give me ten reflective journal prompts on the theme below.\n\n$ARGUMENTS"),
    ("Brainstorm", "as", "[role + problem]", "Solve it as a profession would.",
     "Solve the problem below the way a specific profession would. Input 'role + problem': $ARGUMENTS."),
    ("Brainstorm", "child", "[problem]", "How a curious kid would solve it.",
     "How would a curious, clever child approach the problem below? Use that fresh logic to find an answer.\n\n$ARGUMENTS"),
    # ── Work & Career ────────────────────────────────────────────────────────
    ("Work & Career", "interviewq", "[questions]", "Confident answer prep.",
     "Help me prep confident answers to these interview questions. For each, give a strong structure and a concise sample answer. Questions: $ARGUMENTS."),
    ("Work & Career", "resumebullet", "[bullet]", "Rewrite a resume bullet.",
     "Rewrite this resume bullet to be sharp and results-driven, leading with impact and a number where possible.\n\n$ARGUMENTS"),
    ("Work & Career", "askinterviewer", "[role + company type]", "Smart questions to ask.",
     "Give me smart, specific questions to ask the interviewer for this role and company type: $ARGUMENTS."),
    ("Work & Career", "negotiate", "[the ask]", "Script the negotiation.",
     "Script a professional negotiation for this ask. Cover my opening, likely pushback, and responses. Ask: $ARGUMENTS."),
    ("Work & Career", "reconnect", "[person + context]", "LinkedIn reach-out.",
     "Write a warm, natural LinkedIn reconnection / reach-out message. Person + context: $ARGUMENTS."),
    ("Work & Career", "gap", "[reason]", "Explain a career gap.",
     "Help me explain this career gap honestly and confidently for an interview or cover letter. Reason: $ARGUMENTS."),
    ("Work & Career", "wins", "[notes]", "Accomplishments into five bullets.",
     "Turn these rough notes into five crisp, resume-ready accomplishment bullets with impact.\n\n$ARGUMENTS"),
    ("Work & Career", "oneonone", "[notes]", "Prep a manager 1:1.",
     "Help me prep for a 1:1 with my manager. Turn these notes into talking points and asks: $ARGUMENTS."),
    ("Work & Career", "selfreview", "[paste]", "Self-review from your notes.",
     "Write a strong self-review from the notes below: accomplishments, growth, and goals, in a confident professional tone.\n\n$ARGUMENTS"),
    ("Work & Career", "idontknow", "[situation]", "Say 'I don't know yet' professionally.",
     "Help me say 'I don't know yet' professionally for this situation, showing I'll follow up. Situation: $ARGUMENTS."),
    ("Work & Career", "raise", "[context]", "Script asking for a raise.",
     "Script how I ask for a raise: the case, the number, and how to handle pushback. Context: $ARGUMENTS."),
    # ── Content & Social ─────────────────────────────────────────────────────
    ("Content & Social", "hook", "[topic]", "Five scroll-stopping openers.",
     "Give me five scroll-stopping opening hooks for a post on the topic below.\n\n$ARGUMENTS"),
    ("Content & Social", "caption", "[topic]", "Short caption.",
     "Write a short, punchy social caption for the topic below.\n\n$ARGUMENTS"),
    ("Content & Social", "thread", "[idea]", "One idea, six-post thread.",
     "Turn the idea below into a six-post thread: one clear idea, building post to post.\n\n$ARGUMENTS"),
    ("Content & Social", "caro", "[topic]", "Outlined carousel.",
     "Outline a swipe-worthy carousel, slide by slide, on the topic below.\n\n$ARGUMENTS"),
    ("Content & Social", "repurpose", "[post]", "Three formats from one post.",
     "Repurpose the post below into three different formats (e.g. thread, short post, carousel).\n\n$ARGUMENTS"),
    ("Content & Social", "cta", "[post]", "Three calls-to-action.",
     "Give me three strong calls-to-action for the post below.\n\n$ARGUMENTS"),
    ("Content & Social", "bio", "[details + vibe]", "Short bio in three styles.",
     "Write a short bio in three styles (professional, friendly, bold) from the details and vibe below.\n\n$ARGUMENTS"),
    ("Content & Social", "subject", "[email/post]", "Five subject lines that get opened.",
     "Give me five subject lines that get opened for the email or post below.\n\n$ARGUMENTS"),
    ("Content & Social", "contrarian", "[topic]", "Sharp but defensible counter-take.",
     "Give me a sharp but defensible contrarian take on the topic below, with the reasoning to back it.\n\n$ARGUMENTS"),
    ("Content & Social", "shortpost", "[idea]", "100-word post.",
     "Write a tight 100-word post on the idea below.\n\n$ARGUMENTS"),
    ("Content & Social", "comment", "[post]", "Three sharp replies that add value.",
     "Write three sharp, value-adding replies I could leave on the post below.\n\n$ARGUMENTS"),
    ("Content & Social", "story", "[lesson]", "Turn a lesson into a short story.",
     "Turn the lesson or point below into a short, relatable personal story for a post.\n\n$ARGUMENTS"),
    # ── Meetings & Notes ─────────────────────────────────────────────────────
    ("Meetings & Notes", "meetingnotes", "[transcript]", "Raw notes into clean minutes.",
     "Turn the raw transcript/notes below into clean minutes: decisions, action items (with owners), and key points.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "actionitems", "[notes]", "Pull to-dos and owners.",
     "Pull every action item from the notes below, each with an owner and (if mentioned) a due date.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "standup", "[yesterday + today + blockers]", "Daily standup format.",
     "Format the notes below into a daily standup update: Yesterday / Today / Blockers.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "recap", "[meeting]", "Five-line recap.",
     "Give me a five-line recap of the meeting notes below.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "decisions", "[notes]", "Just the decisions made.",
     "Extract just the decisions made from the notes below, each stated clearly.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "questions", "[topic]", "What to ask.",
     "Given the topic below, list the most important questions I should ask.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "status", "[project]", "Status update.",
     "Write a concise project status update from the notes below: progress, risks, next steps.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "briefme", "[topic + paste]", "Fast pre-meeting briefing.",
     "Give me a fast pre-meeting briefing on the topic and any pasted context below: what I need to know and watch for.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "debrief", "[meeting]", "What went well, what to fix.",
     "Run a debrief on the event or meeting below: what went well, what to fix, and what to do next time.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "tldr", "[paste]", "Shortest summary.",
     "Give me the shortest accurate TL;DR of the text below.\n\n$ARGUMENTS"),
    ("Meetings & Notes", "retro", "[project]", "What worked, what didn't, what's next.",
     "Run a retro on the project below: what worked, what didn't, and what to change next.\n\n$ARGUMENTS"),
]

# A curated, high-signal subset to install locally (job hunt + writing + learning + meetings).
CURATED = [
    "interviewq", "resumebullet", "askinterviewer", "negotiate", "reconnect", "gap", "wins",
    "selfreview", "idontknow", "raise", "oneonone",
    "proof", "cuthalf", "human", "simplify", "tone", "confident", "rewrite5",
    "eli10", "primer", "analogy", "sum3", "compare", "mentalmodel", "prereq",
    "choose", "premortem", "blindspot", "steps",
    "meetingnotes", "actionitems", "standup", "tldr", "briefme", "status",
    "hook", "thread", "bio", "comment", "subject", "shortpost",
]

CATEGORY_ORDER = [
    "Email & Messages", "Write & Edit", "Think & Decide", "Learn & Understand",
    "Plan & Organize", "Brainstorm", "Work & Career", "Content & Social", "Meetings & Notes",
]


def main() -> None:
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cmd_dir = os.path.join(root, "commands")
    os.makedirs(cmd_dir, exist_ok=True)

    names = [c[1] for c in COMMANDS]
    assert len(names) == len(set(names)) == 99, f"expected 99 unique commands, got {len(names)}"

    for _cat, name, hint, desc, body in COMMANDS:
        front = f"---\ndescription: {desc}\nargument-hint: {hint}\n---\n"
        with open(os.path.join(cmd_dir, f"{name}.md"), "w", encoding="utf-8") as f:
            f.write(front + body + "\n")

    # Catalog grouped by category.
    lines = ["# 📖 Command Catalog\n", f"All **{len(COMMANDS)}** commands. Type `/name` and pass your text after it.\n"]
    for cat in CATEGORY_ORDER:
        lines.append(f"\n## {cat}\n")
        lines.append("| Command | What it does | Argument |")
        lines.append("|---------|--------------|----------|")
        for _c, name, hint, desc, _b in [c for c in COMMANDS if c[0] == cat]:
            lines.append(f"| `/{name}` | {desc} | `{hint}` |")
    with open(os.path.join(root, "COMMANDS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # Curated list for the installer.
    with open(os.path.join(root, "curated.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(CURATED) + "\n")

    print(f"generated {len(COMMANDS)} commands → {cmd_dir}")
    print(f"catalog → COMMANDS.md · curated set → curated.txt ({len(CURATED)} commands)")


if __name__ == "__main__":
    main()
