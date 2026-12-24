# multi-bot-agent-framework: illustrated beginner's guide

[中文](README.zh.md)

All figures in this folder are **schematics / teaching diagrams** drawn by the Python scripts in [`scripts/`](scripts/). They show the layout described in the repository documents and contain **no measured data**.

## 1. What is this repository?

This repository holds rules, documents and one small script for splitting work across several AI agents and models: who plans, who writes, who reviews, and when to hand one subtask to another model such as Gemini or DeepSeek.

It started as a skill, [`SKILL.md`](../../SKILL.md), that writes a prompt you can paste to Primary. The other documents add published practice ([`docs/PRACTICE.md`](../../docs/PRACTICE.md)), the role table ([`docs/ROLES.md`](../../docs/ROLES.md)), the review loop ([`docs/REVIEW_LOOP.md`](../../docs/REVIEW_LOOP.md)) and recipes for outside models ([`docs/OUTSOURCING.md`](../../docs/OUTSOURCING.md)).

Terms used below:

- **Primary**: the front-door agent. It talks to the owner, writes briefs, picks options, collects results and merges.
- **Owner**: the user, who sets goals and makes owner decisions.
- **Brief**: the written task description handed to a worker.
- **Role bot**: a bot from a small shared pool that takes one role for one task.
- **Frozen snapshot**: a finished draft saved in a new folder with checksums, so it cannot change while it is reviewed.

## 2. Who does what?

![Roles overview](fig01_roles_overview.png)

**Figure 1.** The owner talks to Primary. Primary works with three kinds of helpers: one project owner ("Unassigned") per project, a shared pool of role bots (executor, reviewer, polisher, look-only planner), and optionally outside models called through [`scripts/ask_model.py`](../../scripts/ask_model.py).

| Role | Does | Does not |
| --- | --- | --- |
| Primary | talks to the owner, writes briefs, picks options, merges | write long content itself |
| Project owner | holds one project's state and history | take a second project |
| Executor | does the work in a sandbox, freezes each snapshot | review its own snapshot |
| Reviewer | reads a frozen snapshot, writes findings, PASS or FAIL | edit files |
| Polisher | rewrites finished prose for readability | change facts, numbers, commands |
| Look-only planner | gives a plan, a comparison, or a visual check | log in, edit, open PRs |

## 3. A role lasts for one task

![Role lifecycle](fig02_role_assignment_lifecycle.png)

**Figure 2.** A role is an assignment written in the brief, not a permanent title in the bot's name. A role bot is asked for, given one persona, does that task, and is released. A later project may give it a different persona. If a seat is busy, the brief says so, and Primary waits or uses a free seat instead of creating a new bot.

## 4. The review loop

![Review loop](fig03_review_loop.png)

**Figure 3.** The writer freezes a draft. Reviewers read the frozen folder and write findings only. Findings are **blocking** (must fix before merge) or **non-blocking**. Each report ends with PASS or FAIL; FAIL means at least one blocking finding. The main agent decides each finding and sends fixes to the original writer, and the next revision goes into a new folder. The loop repeats until every reviewer reports PASS. If the same finding comes back three times, work stops and the owner is asked. Polishing happens only after all reviewers PASS, followed by a diff check.

## 5. Handing one subtask to another model

![Outside models](fig04_outside_models_and_ask_model.png)

**Figure 4.** Four recipes: plan high and do cheap; cross-family review; long-context reading; polish only. The script [`scripts/ask_model.py`](../../scripts/ask_model.py) sends one prompt file to an OpenAI-compatible endpoint and saves the answer. It refuses to overwrite an existing answer or `.meta.json` file, records sha256 hashes and token usage in `.meta.json`, and exits with code 3 if the model returns no answer text. `--dry-run` prints the request and makes no network call. Owner decisions, deleting, publishing and safety refusals are not handed off.

## 6. An end-to-end example

![Example run](fig05_example_end_to_end.png)

**Figure 5.** The example in [`examples/gemini-deepseek-review.md`](../../examples/gemini-deepseek-review.md): DeepSeek plans, an executor bot writes, Gemini and a subject reviewer bot review, a polisher bot rewrites prose only, and the PR is opened. The stated outcome is one PR that adds `docs/METHODS.md`.

## 7. Reproducing the figures

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py            # needs Python 3 and Pillow; uses Noto Sans CJK and DejaVu Sans Mono
```

The script writes the five PNG files into `figures/verified_20261224/` and refuses to overwrite existing files. If the files already exist, give another output folder as the first argument. Licences and SHA-256 checksums are listed in [`FIGURE_ATTRIBUTION_20261224.md`](../../FIGURE_ATTRIBUTION_20261224.md).
