# Callback

**An AI agent that runs your job search with you, from the CV review to the signed offer.**

Named after the call every job seeker is waiting for. Clone it, open it in the AI agent you already use, and type `start`: it reviews your CV and LinkedIn, plans the search, finds vacancies, applies with you, follows up, prepares you for interviews, and shows you in numbers what is working.

It runs in Claude Code, Codex, GitHub Copilot, Cursor and Gemini CLI. Nothing to install: the instructions are Markdown, the tools are plain Python with no packages.

![The dashboard the agent builds from your tracker, shown here with invented data](docs/dashboard.png)

## Start

```bash
git clone https://github.com/maksymdonets/callback.git
```

```bash
cd callback
```

Open the folder in your agent and type:

```text
start
```

The agent says in a few lines what it can do and asks which language you want and what you need: a CV review, a LinkedIn review, the whole job search, or something specific. Then it does exactly that. You can also just send your CV or your LinkedIn link.

## What it does

| Stage | What you get |
|---|---|
| CV review | Checked against a clear standard: one or two pages, every key term at the top, courses by year. A score out of 100 that separates major problems from polish, the ten-second test, what works, the few changes that matter with the text before and after, the score after them, and the corrected CV in your own design, or in a clean one-column layout in a few colour variants if yours confuses application software. No questionnaire, no requests for numbers |
| LinkedIn review | The agent reads your profile and settings in your browser and checks them against the same kind of standard: a score out of 100 that separates major problems from polish, the photo and the ten-second test, what works, what to change with ready text, the score after the changes |
| Intake | Only if you are looking: short rounds of questions on what the documents cannot show, such as your limits and your pay. Asked once, saved, never asked again |
| Strategy | Your positioning in one sentence, a reality check against the market with sources, target companies, a weekly plan |
| Platforms | Where to look for your role and country, what you need to register for, alerts, a scanner for company career pages |
| Daily search | New vacancies found, filtered, scored and recorded, including the ones skipped and why |
| Applications | Forms read first, your questions asked in one message, answers written from your real experience, submission confirmed and logged |
| Outreach | Before each strong application: the recruiter, people on the team, anyone you know there. A draft for each, a referral request where it fits, follow-ups on time |
| Chances | An honest verdict for one vacancy or the whole search: demand, fit, what your limits cost, what would raise the odds |
| Inbox | Replies sorted, the tracker updated, answers drafted, calls scheduled |
| Interviews | Company research, likely questions, your stories, mock interviews, a debrief after each one |
| Offer | Terms checked, options compared, a negotiation prepared, the search closed properly |
| Weekly review | Your funnel by channel, a diagnosis with the reasoning shown, one to three changes for next week |
| Add-ons | A few skills and tools from other projects that fit you, such as a browser server, Word and PDF skills, career-ops or ResumeSkills: checked, installed with your yes, and each fitted into a step of the search |

You can also come for one thing: "review my CV", "fix my LinkedIn", "what are my chances for this vacancy", "I have an interview on Thursday", "help me decide on this offer". Each part works alone.

## Commands

Type a command, or just say what you need in your own language. In Claude Code, Cursor, Copilot and Gemini CLI a command starts with `/`, in Codex with `$`; everywhere else type the word.

| Command | What it does |
|---|---|
| `job-start` | Start the full job search, or continue it from where the last session stopped |
| `job-cv` | Review a CV or resume: a score, what works, what to change with the text ready, a clean PDF |
| `job-linkedin` | Review a LinkedIn profile, photo and settings: a score, what works, what to change, ready text |
| `job-chances` | Assess the chances honestly, for one vacancy or for the whole search, with the evidence shown |
| `job-strategy` | Set the positioning, check it against the market, pick target companies and a weekly plan |
| `job-platforms` | Choose the job platforms for this role and country, and list what to register for |
| `job-find` | Run the daily search: collect new vacancies, filter, score and record every decision |
| `job-apply` | Apply to a vacancy or to the shortlist: read the forms, ask once, submit, confirm, record |
| `job-outreach` | Find the right person and draft a referral request, a note to a recruiter or a follow-up |
| `job-inbox` | Go through replies and recruiter messages, update the tracker and draft the answers |
| `job-interview` | Prepare for an interview, run a mock interview, or debrief after one |
| `job-offer` | Check an offer, compare the options, prepare the negotiation and close the search |
| `job-review` | Show the numbers by channel, diagnose what is and is not working, agree on changes |
| `job-daily` | Do a whole day of the search in one go: replies, follow-ups, new vacancies, applications, report |
| `job-schedule` | Agree on the limits and approvals for unattended runs and set up the daily schedule |
| `job-skills` | Choose add-on skills and tools from other projects for this search, install them with approval, fit them in |
| `job-status` | Show in a few lines where the search stands and what is due today |
| `job-help` | List the commands and what each one does |

## Every day, by itself

Once the setup is done, the agent can run the whole day on a schedule: read replies, send follow-ups, find and score vacancies, apply, look for the recruiter and the people on the team, and leave you a short list of what needs you. You decide how far it goes: at the default level it prepares everything and waits for one yes; at the delegate level it submits applications whose answers you approved and sends messages from templates you approved. Setup and limits: [docs/automation.md](docs/automation.md).

## What it will not do

- **Invent anything about you.** Every line it writes comes from your CV or from what you tell it. When a form asks for experience you do not have, it says so and offers the closest real experience.
- **Send anything without your approval**, unless you choose to delegate that. Messages to people are always shown to you first.
- **Guess the answers that cannot be taken back.** Residency, work authorisation, salary, start date: it asks once and remembers.
- **Touch your passwords, CAPTCHAs, tests or live interviews.** It fills in sign-up forms and prepares everything else, then gives you a short list of what needs your hands.
- **Spam.** No bulk auto-applying, no mass messages, no tricks aimed at screening software.

You choose how much it does alone:

| Level | The agent | You |
|---|---|---|
| 0, prepare | Finds, scores, drafts | Submit everything yourself |
| 1, confirm (default) | Fills forms and prepares messages | Approve each batch |
| 2, delegate | Submits applications whose answers you already approved, sends messages from templates you approved | Approve other messages and anything new |

## The numbers

Every application, skip and message is recorded in a small CSV tracker. From it the agent reports:

- the funnel: applied, any reply, conversation, interview, offer
- each channel separately: one-click applications, company sites, referrals, outreach, recruiters who wrote first
- how long replies take and which applications have gone silent
- why vacancies were skipped
- a diagnosis in plain words, each finding with the numbers behind it

Try it on invented data before you have your own:

```bash
python3 examples/build_demo.py
```

```bash
JOBSEARCH_TODAY=2026-03-16 python3 tools/metrics.py --data examples/demo/tracker
```

## Why it works this way

The design follows the evidence in [reference/benchmarks.md](reference/benchmarks.md). In Ashby's data on more than 38 million applications, about 3% of cold applicants reached an interview, against about 25% of people a recruiter found and about 40% of people who were referred. So the agent treats cold applying as one channel out of four, puts real effort into your profile and into writing to people, and measures each channel so you can see where your own replies come from.

A sent application cannot be edited, so the agent reads every form before it types, asks before anything that cannot be undone, and reports only what it could confirm. [docs/rules.md](docs/rules.md) lists each rule with its reason.

## Your data

Everything about you is stored in the `my/` folder on your machine. Git tracks only Callback's own files, so `my/`, anything else you put into the folder (a CV, a LinkedIn export, notes) and your agent's personal settings and add-ons stay out of every commit, even if you fork the repository and push it. The tools make no network calls except `tools/scan.py`, which reads public vacancy feeds and sends nothing about you.

In Claude Code, `.claude/settings.json` lets a few safe actions run without a prompt, so a review does not stop halfway: web search and reading pages, the four tools in `tools/`, `pdftotext`, `pdfinfo`, `pdffonts` and `pdftohtml -stdout`, read-only checks of installed add-ons, and edits inside `my/`. Everything else still asks.

What your AI agent sends to its provider is governed by that provider's terms. See [docs/privacy-and-safety.md](docs/privacy-and-safety.md).

## Agents

| Agent | How it picks up the instructions |
|---|---|
| Claude Code (terminal, desktop, web, IDE) | `CLAUDE.md` imports `AGENTS.md` |
| Codex | Reads `AGENTS.md` |
| GitHub Copilot (agent mode, coding agent, CLI) | Reads `AGENTS.md` and `.github/copilot-instructions.md` |
| Cursor and other tools that follow the AGENTS.md convention | Reads `AGENTS.md` |
| Gemini CLI | `.gemini/settings.json` points it to `AGENTS.md` |

A chat app with no access to files can still use the playbooks as uploaded knowledge, with limits. Details and how to connect a browser, mail and calendar: [docs/setup.md](docs/setup.md).

The agent does more when it can do more. With a browser in your logged-in session it reads job boards as you and fills forms. A browser server that can search the page, such as Playwright MCP 0.0.78 or newer, keeps this cheap: it reads only what it needs instead of the whole page ([setup](docs/setup.md)). With mail access it finds replies. Without them it prepares everything and you click.

## Tools

Python 3.9 or newer, standard library only.

| Tool | What it does |
|---|---|
| `tools/tracker.py` | The application tracker: duplicates caught, dates kept consistent, a backup before every write |
| `tools/metrics.py` | The report and the diagnosis, as Markdown, JSON or a self-contained HTML page |
| `tools/scan.py` | Reads public vacancy feeds (Greenhouse, Lever, Ashby, SmartRecruiters, Recruitee and six remote-job boards) with your filters |
| `tools/cv.py` | Turns a CV written in Markdown into a clean one-column page and PDF, in your colour and font |

```bash
python3 -m unittest discover -s tests
```

## Layout

```text
AGENTS.md        the agent's standing brief
playbooks/       one step-by-step guide per stage and per service
reference/       the CV and LinkedIn standards, scoring, red flags, benchmarks
docs/            setup, automation, privacy, the rules with their reasons
templates/       the files the agent fills for you
tools/           tracker, metrics, scanner, CV builder
examples/        invented data for trying the report
dev/             how to change your copy, and the command generator
my/              your private data (git-ignored)
```

## Works with other projects

[career-ops](https://github.com/career-ops-hq/career-ops) and [ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) are larger open-source projects with deep vacancy evaluation and CV generation; both stop before submitting. Callback is aimed elsewhere: a guided path for one person from the first question to the offer, including the LinkedIn profile, outreach and applying with approval.

You do not have to choose. Type `job-skills` and Callback looks at your search and your setup, suggests up to three add-ons from [a checked list](reference/skills.md) (browser servers, Anthropic's document skills, career-ops, ai-job-search, ResumeSkills, Resume-Matcher), reads each one before installing it with your yes, and writes down which step of the search each one serves. Callback's rules apply to all of them: no invented facts, no bulk applying, nothing sent without your approval. Tools that apply in bulk or scrape LinkedIn are on the list too, with the reason they are not recommended.

## Changes

Callback is a personal project, shared as it is. Clone it or fork it and use it freely; it takes no issues or pull requests. To adapt your own copy, start with [dev/README.md](dev/README.md).

## License

MIT. See [LICENSE](LICENSE).

Nothing here is legal, tax or immigration advice. Where a question needs a professional, the agent says so.
