# 🧭 When to use which command

The hard part isn't the commands — it's remembering one exists at the moment you need it. This
guide is organized by **situation**: find the moment you're in, grab the command.

**How to use any of them:** type the command, then your text after it.
```
/eli10 how does HTTPS work
/resumebullet built a data pipeline that cut report time 80%
/tldr <paste a long doc>
```
Each command is just a Markdown file in `~/.claude/commands/` — open one and edit it to taste.

---

## 💼 Job hunting & career  ← if you're job-searching, live here
| When you're… | Use | Example |
|---|---|---|
| Prepping answers for an interview | `/interviewq` | `/interviewq tell me about a time you optimized cost in a system` |
| Figuring out what to ask *them* | `/askinterviewer` | `/askinterviewer senior backend role at a Series A startup` |
| Updating your resume | `/resumebullet` · `/wins` | `/resumebullet built an OS for AI agents, 109 tests` |
| Reaching out / reconnecting on LinkedIn | `/reconnect` | `/reconnect Nicolas Keller, met around AI deal-sourcing, want to talk agent tools` |
| Asked about an employment gap | `/gap` | `/gap took 6 months to build an open-source portfolio` |
| Negotiating salary or an offer | `/raise` · `/negotiate` | `/negotiate they offered 18L, I want 24L` |
| Writing a self-review / prepping a 1:1 | `/selfreview` · `/oneonone` | |
| You don't know an answer (interview or work) | `/idontknow` | |

## ✉️ Email & messages
| When… | Use |
|---|---|
| You need to turn something down | `/decline` · `/sayno` |
| The email is too long or too stiff | `/shorten` · `/cuthalf` · `/warmer` |
| Someone hasn't replied | `/followup` |
| You have bullets, need a real email | `/bullets2email` |
| You're delivering hard / awkward news | `/hardmsg` |
| You sound too apologetic | `/confident` |
| You're going on leave | `/ooo` |
| You're introducing two people | `/intro` |
| You want to thank someone well | `/thanks` |

## ✍️ Writing & editing (posts, docs, anything)
| When… | Use |
|---|---|
| Final pass for typos/grammar | `/proof` |
| It's too wordy | `/cuthalf` |
| It reads robotic / "AI-ish" | `/human` |
| It's flat and passive | `/active` |
| The opening is weak | `/openers` |
| You want options to pick from | `/rewrite5` · `/titles` |
| You need a different vibe | `/tone` |
| It's too complex | `/simplify` |
| It needs concrete examples | `/examples` |
| You suspect filler words | `/filler` |

## 📚 Learning something new
| When… | Use |
|---|---|
| The topic is brand new | `/eli10` · `/primer` |
| You need intuition, not jargon | `/analogy` · `/mentalmodel` |
| You don't know where to start | `/prereq` |
| You want to test yourself | `/quiz` |
| You're confusing two things | `/compare` |
| You have a wall of text to digest | `/sum3` · `/tldr` |
| You need the vocabulary | `/glossary` |
| You want to avoid beginner mistakes | `/myths` |
| You're not even sure what to ask | `/askbetter` |

## 🤔 Decisions & thinking
| When… | Use |
|---|---|
| You're stuck between options | `/choose` · `/realpc` |
| You're worried you're missing something | `/blindspot` · `/premortem` |
| You want someone to push back | `/devil` · `/skeptic` · `/steelman` |
| The problem is tangled | `/steps` |
| You want to see knock-on effects | `/ripple` |
| You want to validate an idea cheaply | `/mintest` |

## 🗂️ Planning & organizing
| When… | Use |
|---|---|
| Planning your week | `/week` · `/prioritize` |
| Big goal with a deadline | `/milestones` |
| Running a task or event | `/checklist` · `/schedule` · `/order` |
| A meeting is coming up | `/agenda` |
| You have limited time to prep | `/preptime` |
| Building a habit/routine | `/routine` |
| Life admin (trips, meals) | `/pack` · `/meals` |

## 💡 Brainstorming
| When… | Use |
|---|---|
| You need lots of ideas fast | `/ideas20` · `/unusual` |
| You're naming something | `/names` |
| You want a fresh angle | `/angle` · `/combine` · `/metaphor` |
| You're stuck on a gift | `/gifts` |
| You want another perspective | `/as` · `/child` |
| You want to reflect / journal | `/journal10` |
| You need to break the ice | `/starters` |

## 📣 Content & social (LinkedIn, X, etc.)  ← for your build-in-public posts
| When… | Use |
|---|---|
| Starting a post and need a hook | `/hook` |
| Turning one idea into a thread | `/thread` |
| Planning a carousel | `/caro` |
| Writing something short & punchy | `/shortpost` |
| Reusing an old post | `/repurpose` |
| You need a call-to-action | `/cta` |
| Writing your bio | `/bio` |
| You want it actually opened | `/subject` |
| You have a spicy-but-true take | `/contrarian` |
| Replying to someone's post | `/comment` |
| Making it story-driven | `/story` |
| Just need a caption | `/caption` |

## 📝 Meetings & notes
| When… | Use |
|---|---|
| The meeting just ended | `/meetingnotes` · `/actionitems` · `/recap` · `/decisions` |
| It's standup time | `/standup` |
| Someone wants a status update | `/status` |
| A meeting is about to start | `/briefme` · `/questions` |
| A project/event wrapped | `/debrief` · `/retro` |
| You have a long doc to shrink | `/tldr` |

---

## 💡 Pro tips
- **Chain them.** Draft with `/bullets2email`, then tighten with `/cuthalf`, then `/confident`.
- **They're yours.** Don't like a command's output style? Edit its file in `~/.claude/commands/`.
- **No args needed.** Many work on whatever you paste — `/tldr`, `/proof`, `/human`, `/actionitems`.
- **Make new ones.** Copy any file in `commands/`, rename it, change the body. That's a new command.
