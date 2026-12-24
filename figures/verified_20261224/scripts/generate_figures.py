#!/usr/bin/env python3
"""Generate the multi-bot-agent-framework teaching schematics (schematic only; no measurements).

Writes PNG files to the parent folder of this script's folder. Existing files are never overwritten.
Usage: python3 generate_figures.py [output_dir]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_helpers import Canvas, PAL, INK, MUTED, LINE  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
TAG = "Schematic / 教学示意图 - drawn from the repository docs, not measured data"


def out(name):
    return os.path.join(OUT, name)


def fig1():
    c = Canvas(2000, 1200, "Who does what: owner, Primary, project owners and role bots",
               "A staffing layout from SKILL.md and docs/ROLES.md", TAG)
    c.card(800, 170, 400, 110, "Owner (the user)", "sets goals and decides", "gray", tsize=30, bsize=24)
    c.arrow((1000, 280), (1000, 330))
    c.card(640, 335, 720, 150, "Primary", "front door: talks to the owner, writes briefs,\npicks options, collects results, merges".replace("\\n", "\n"), "purple", tsize=32, bsize=24)
    # project owners
    c.card(80, 600, 520, 250, "Unassigned: project owners", None, "blue", tsize=29)
    for i, t in enumerate(["Project A owner", "Project B owner", "Project C owner"]):
        c.box(110, 675 + i * 55, 460, 46, "white", radius=10, width=2)
        c.text(340, 698 + i * 55, t + "  (one project each)", 22, False, INK, anchor="mm")
    # role pool
    c.card(700, 600, 620, 400, "Shared role pool", None, "teal", tsize=29)
    roles = [("Executor", "does the work, freezes snapshots"),
             ("Reviewer", "reads a frozen snapshot, PASS/FAIL"),
             ("Polisher", "rewrites prose, keeps facts"),
             ("Look-only planner", "plan, comparison, visual check")]
    for i, (t, b) in enumerate(roles):
        c.box(730, 670 + i * 80, 560, 68, "white", radius=10, width=2)
        c.text(750, 680 + i * 80, t, 24, True, PAL["teal"][1])
        c.text(750, 710 + i * 80, b, 21, False, INK)
    # outside models
    c.card(1420, 600, 500, 250, "Outside models (optional)", None, "orange", tsize=29)
    for i, t in enumerate(["DeepSeek: plan, long reading", "Gemini: cross-family review", "called via scripts/ask_model.py"]):
        c.box(1450, 675 + i * 55, 440, 46, "white", radius=10, width=2)
        c.text(1670, 698 + i * 55, t, 22, False, INK, anchor="mm")
    c.elbow([(800, 485), (800, 540), (340, 540), (340, 595)])
    c.arrow((1000, 485), (1000, 595))
    c.elbow([(1200, 485), (1200, 540), (1670, 540), (1670, 595)])
    c.text(1000, 1050, "One project owner per project.  A role bot holds one persona for one task, then is released.",
           26, True, INK, anchor="ma")
    c.text(1000, 1095, "The bot that writes and the bot that reviews are always different bots.", 25, False, MUTED, anchor="ma")
    c.save(out("fig01_roles_overview.png"))


def fig2():
    c = Canvas(2000, 1120, "A role is an assignment for one task, not a permanent title",
               "How a shared role bot is borrowed and released (SKILL.md, docs/ROLES.md)", TAG)
    steps = [
        ("1  Ask", "A project asks for a\nrole bot from the pool", "blue"),
        ("2  Assign", "The brief names the persona:\n'reviewer for this PR only'", "purple"),
        ("3  Work", "The bot does only that\npersona, for that one task", "teal"),
        ("4  Release", "When the task is done,\nthe bot is released", "green"),
        ("5  Reuse", "A later project may give\nit a different persona", "orange"),
    ]
    xs = [70, 450, 830, 1210, 1590]
    for (t, b, col), x in zip(steps, xs):
        c.box(x, 200, 340, 220, col)
        c.text(x + 170, 222, t, 30, True, PAL[col][1], anchor="ma")
        yy = 290
        for ln in b.split("\n"):
            c.text(x + 170, yy, ln, 22, False, INK, anchor="ma")
            yy += 34
    for x in xs[:-1]:
        c.arrow((x + 340, 310), (x + 378, 310))
    c.lines_card(70, 500, 900, 500, "Rules for the shared pool", [
        "- One role bot, one persona, one task.",
        "- Do not give it a second persona, or a task",
        "  that clashes with the one it already has.",
        "- Retask it only after the project that holds",
        "  it has finished with it.",
        "- If the seat is busy, wait or use a free seat.",
        "  Do not create a new bot to skip the wait.",
        "- One project may use several role bots at once."], "blue", tsize=30, bsize=25)
    c.lines_card(1030, 500, 900, 500, "Lines to put in the brief", [
        "Role bots for this task only:",
        "- <sidebar label>: <persona for this task>",
        "",
        "Busy seats, do not retask:",
        "- <sidebar label>: held by project <name>",
        "  until <condition>",
        "",
        "The writer and the reviewer are different bots."], "yellow", tsize=30, bsize=25)
    c.save(out("fig02_role_assignment_lifecycle.png"))


def fig3():
    c = Canvas(2100, 1180, "The review loop",
               "Frozen snapshots, blocking and non-blocking findings, PASS or FAIL (docs/REVIEW_LOOP.md)", TAG)
    steps = [
        ("1  Write and freeze", "Writer finishes a draft and\nfreezes it: one new folder,\nSHA256SUMS, CHANGES_vN.md", "blue"),
        ("2  Review", "Each reviewer reads the frozen\nfolder and writes a new report.\nReviewers do not edit.", "purple"),
        ("3  Findings", "Blocking: must fix before merge\nNon-blocking: should fix\nEnds with PASS or FAIL", "orange"),
        ("4  Decide", "The main agent decides each\nfinding, records it in the plan,\nsends fixes to the writer", "teal"),
        ("5  Next revision", "Fixes go into a new folder.\nEarlier revisions are kept.\nReview again.", "green"),
    ]
    xs = [50, 460, 870, 1280, 1690]
    for (t, b, col), x in zip(steps, xs):
        c.box(x, 190, 360, 250, col)
        c.text(x + 180, 210, t, 28, True, PAL[col][1], anchor="ma")
        yy = 275
        for ln in b.split("\n"):
            c.text(x + 180, yy, ln, 21, False, INK, anchor="ma")
            yy += 34
    for x in xs[:-1]:
        c.arrow((x + 360, 315), (x + 408, 315))
    c.elbow([(1870, 440), (1870, 500), (230, 500), (230, 445)])
    c.text(1050, 510, "repeat until every reviewer reports PASS", 23, False, MUTED, anchor="ma")
    c.lines_card(50, 580, 980, 330, "Choosing reviewers", [
        "- Never the writer.",
        "- A different model family when one is available.",
        "- Subject reviewers (for example genetics,",
        "  methods, literature) each check their own area.",
        "- All reviewers must PASS."], "blue", tsize=30, bsize=25)
    c.lines_card(1070, 580, 980, 330, "Stop rule and polish", [
        "- If the same finding comes back three times,",
        "  stop and ask the owner.",
        "- Polish comes only after all reviewers PASS.",
        "- The polished text is diffed against the",
        "  reviewed text before it is published."], "red", tsize=30, bsize=25)
    c.card(50, 950, 2000, 140, "Output of a review", "Findings only, with no edits.  FAIL means at least one blocking finding.", "gray", tsize=30, bsize=26)
    c.save(out("fig03_review_loop.png"))


def fig4():
    c = Canvas(2000, 1240, "Handing one subtask to another model",
               "Four recipes from docs/OUTSOURCING.md, and how scripts/ask_model.py behaves", TAG)
    rec = [
        ("A  Plan high, do cheap", "A strong reasoning model writes\nthe plan. A cheaper fast model\napplies one step at a time.\nChecks run after each step.", "purple"),
        ("B  Cross-family review", "Writer model A drafts.\nReviewer model B, from another\nfamily, returns findings only.\nWith two reviewers, swap the order.", "blue"),
        ("C  Long-context reader", "Give the whole folder to a\n1M-context model and ask for a\nmap of which file covers what,\nwith line numbers.", "teal"),
        ("D  Polish only", "The polisher gets finished text\nplus items that must stay\nbyte-identical. Diff and reject\nany change to them.", "orange"),
    ]
    xs = [60, 535, 1010, 1485]
    for (t, b, col), x in zip(rec, xs):
        c.box(x, 180, 455, 300, col)
        c.text(x + 227, 200, t, 27, True, PAL[col][1], anchor="ma")
        yy = 265
        for ln in b.split("\n"):
            c.text(x + 227, yy, ln, 21, False, INK, anchor="ma")
            yy += 34
    c.lines_card(60, 530, 1880, 250, "Command pattern", [
        "python3 scripts/ask_model.py --provider deepseek --model deepseek-v4-pro --effort max ",
        "  --prompt brief.md --out plan_v1.md",
        "python3 scripts/ask_model.py --provider gemini --model gemini-4-hydrogen ",
        "  --prompt review_request.md --out review_v1.md --dry-run      # prints the request, no network call"],
        "gray", tsize=28, bsize=23, mono=True)
    safe = [
        ("Never overwrites", "refuses if the answer file or\nits .meta.json already exists,\nbefore the paid call", "green"),
        ("Records hashes", "writes .meta.json with the\nprompt and answer sha256\nand token usage", "green"),
        ("Empty answer", "writes no answer file, saves\n<out>.empty-response.json,\nexits with code 3", "green"),
        ("Stays with the owner", "owner decisions, deleting,\npublishing and safety refusals\nare not handed off", "red"),
    ]
    for (t, b, col), x in zip(safe, xs):
        c.box(x, 830, 455, 230, col)
        c.text(x + 227, 848, t, 26, True, PAL[col][1], anchor="ma")
        yy = 905
        for ln in b.split("\n"):
            c.text(x + 227, yy, ln, 21, False, INK, anchor="ma")
            yy += 34
    c.arrow((1000, 780), (1000, 825))
    c.save(out("fig04_outside_models_and_ask_model.png"))


def fig5():
    c = Canvas(2100, 1100, "Example run: DeepSeek plans, Gemini reviews, Primary decides",
               "Steps from examples/gemini-deepseek-review.md (task: add docs/METHODS.md in one PR)", TAG)
    steps = [
        ("Step 1  Plan", "brief.md goes to\ndeepseek-v4-pro, effort max\n-> plan_v1.md\nPrimary reads, fixes,\nrecords sha256", "purple", "outside model"),
        ("Step 2  Write", "executor bot writes\ndocs/METHODS.md from\nplan_v1.md and freezes\nthe first snapshot", "blue", "role bot"),
        ("Step 3  Review", "frozen file + REVIEW_LOOP.md\nto gemini-4-hydrogen\nsubject reviewer bot also\nreviews; both must PASS", "orange", "outside model + role bot"),
        ("Step 4  Polish", "polisher bot rewrites\nprose only; diff numbers,\ncommands and paths against\nthe first snapshot", "teal", "role bot"),
        ("Step 5  PR", "open the PR\nreport the PR link\nand status only", "green", "Primary"),
    ]
    xs = [50, 460, 870, 1280, 1690]
    for (t, b, col, who), x in zip(steps, xs):
        c.box(x, 200, 360, 360, col)
        c.text(x + 180, 220, t, 29, True, PAL[col][1], anchor="ma")
        c.pill(x + 40, 275, who, "white", size=20)
        yy = 340
        for ln in b.split("\n"):
            c.text(x + 180, yy, ln, 21, False, INK, anchor="ma")
            yy += 34
    for x in xs[:-1]:
        c.arrow((x + 360, 380), (x + 408, 380))
    c.lines_card(50, 640, 2000, 340, "What this example shows", [
        "- Planning and review go to models from different families; writing, polishing and the PR stay with role bots and Primary.",
        "- Every hand-off names the input file, the output file and who checks the result.",
        "- The review step uses a frozen snapshot, so the reviewed text cannot change while it is being read.",
        "- The polish step is checked by a diff: numbers, commands and paths must match the reviewed snapshot.",
        "- Outcome stated up front: one PR that adds docs/METHODS.md; no other file changes."], "gray", tsize=30, bsize=25)
    c.save(out("fig05_example_end_to_end.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig1(); fig2(); fig3(); fig4(); fig5()
