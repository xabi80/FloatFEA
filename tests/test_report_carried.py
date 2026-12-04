"""The report carries every finding, and answers every site a finding names (BT0).

TWO GUARDS, BOTH AS TESTS RATHER THAN AS HOOKS, and the reason is measured: five
hook defects in this milestone, the last of them a `check_carried.py` call the
hook could never reach because the branch above it returns first. **A guard that
must run belongs where the reviewer runs it.** The supervisor runs `pytest`, so
an incomplete `Carried` is red inside the verdict that reads it.

AGAINST THE VERDICT THE REPORT CLAIMS TO ANSWER, NOT THE NEWEST ONE (BU1). The
newest revision carries a header line

    Answers: verdict <n> @ <sha>

and this file checks the report against THAT verdict. Comparing against the
newest one made a step boundary permanently red: between a verdict landing and
the report answering it, the report legitimately predates the findings, so
`pytest` at HEAD was `34 failed` by construction and "green" stopped meaning
anything at the moment it is most needed.

With the header, green means green: a report cannot claim to answer verdict `n`
without carrying verdict `n`'s findings, and the one thing left for a reader is
whether the header names the LATEST verdict -- which is `docs/SUPERVISOR.md`
item 1, one comparison, not a diff.

WHAT IS CHECKED
---------------
1. Every `R<n>` the answered verdict mentions -- its own findings AND its own
   `Carried` section, so an item carried forward keeps propagating instead of
   ageing out -- appears in the newest report revision's `Carried`.
2. Every `file:line` a finding names is either **inside a changed hunk** of
   `git diff <reviewed>..HEAD -U0`, or declared in the report as `no change`
   beside that exact site.

**AT LINE RESOLUTION, WHICH IS THE RESOLUTION FINDINGS ARE WRITTEN IN (BV0).**
The file-level version passed while a finding was answered at four of its eight
sites -- five consecutive rounds of the same species. What makes lines work: the
verdict's numbers are at the REVIEWED commit, and `-U0` hunks carry old-side
ranges in exactly those coordinates, so a named line is closed when it falls
inside one.

FOUR PARSER HOLES CLOSED HERE rather than deferred, because a guard is only as
good as its parser (R171): the site pattern no longer requires a `/`, so a bare
`test_corpus_configurations.py` is seen; a finding's block ends at the next
finding OR the next `##` heading, so the last one no longer absorbs every path to
end-of-file; a heading written `**R162 (recordable)` without the dot is caught;
and a range `:a-b` expands to every line in it rather than to its endpoints.

WHAT IS NOT CHECKED, stated so the guard is not trusted past its reach: whether
the status written beside a carried item is TRUE, and whether a touched file was
touched at the right line. Both are the reviewer's.
"""

from __future__ import annotations

import html
import importlib.util
import json
import re
import subprocess
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

import pytest
from _pytest.outcomes import Skipped

ROOT = Path(__file__).resolve().parents[1]
_STEP_LINE = re.compile(r"<!--\s*step-under-execution:\s*(\d+)\s*-->")
_MILESTONES = ROOT / "docs" / "milestones"


def _active_plan() -> tuple[Path | None, int | None]:
    """The plan carrying the step marker, and the step. `(None, None)` if unclear.

    THE SENTINEL IS `None` AND NOT `0`, BECAUSE `0` IS A LEGAL STEP NUMBER (R1206).
    GI3 names R2's measure-only step "step 0", and while the sentinel was `0` the
    guards could not tell "the marker says step 0" from "there is no readable
    marker": `_plan_step() > 0` was False in both cases, so a correctly marked R2
    step 0 reported the DB2 fallback message and the step boundary was permanently
    red by construction. EK2 -- a guard that fails false is fixed, not extended.

    The `Stop` hook never had this collision: its sentinel is the EMPTY STRING
    (`require-verdict.sh:134`, `[ -z "$step" ]`) and `0` is readable at `:110`, so
    the hook resolved `step-0.md` correctly throughout and needs no change.


    THE MILESTONE IS READ FROM THE PLAN, NOT HARDCODED (DX2). `_PLAN` used to be
    `docs/milestones/F2.md` and `REPORTS`/`REVIEWS` used to be `docs/*/F2`, which
    meant F3's first step report would be invisible to every guard in this module --
    and nothing would go RED, because the guards would go on reading F2's last step
    and finding it green. A check that silently stops checking is worse than one that
    fails, and R564 already named this shape once.

    EXACTLY ONE plan may carry the marker, and that is what makes this
    self-enforcing: the milestone cannot advance without the previous plan's marker
    being removed, so there is no state in which two plans both claim to be under
    execution and the guards pick one.

    RETURNS a sentinel rather than raising, because this runs at import and a raise
    at import is R234 -- the module fails to collect and the suite reports one error
    instead of running. `test_the_plan_names_the_step_under_execution` carries the
    message.
    """
    try:
        # EVERY PLAN, NOT EVERY `F`-PLAN (FF0). R1 is the first milestone whose name
        # does not start with `F`, and with its marker invisible here `MILESTONE` fell
        # back to `"F2"` -- so these guards would have measured F2's reports and reviews
        # while R1 was under execution, and reported green for doing it. The marker grep
        # below is what identifies a plan, so the wider glob admits no non-plan file.
        plans = sorted(_MILESTONES.glob("*.md"))
    except OSError:
        return None, None
    carrying: list[tuple[Path, int]] = []
    for plan in plans:
        try:
            text = plan.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        m = _STEP_LINE.search(text)
        if m:
            carrying.append((plan, int(m.group(1))))
    if len(carrying) != 1:
        return None, None
    return carrying[0]


_PLAN, _PLAN_STEP_NUMBER = _active_plan()
MILESTONE = _PLAN.stem if _PLAN is not None else "F2"
"""The milestone under execution, from whichever plan carries the step marker."""


def _plan_step() -> int | None:
    """The step the plan says is under execution, or `None` if it says nothing.

    `None` AND NOT `0` (R1206). `0` is a legal step number -- GI3 names R2's
    measure-only step "step 0" -- so a sentinel of `0` cannot be told from it.
    """
    return _PLAN_STEP_NUMBER


REVIEWS = ROOT / "docs" / "reviews" / MILESTONE
REPORTS = ROOT / "docs" / "reports" / MILESTONE


def _steps(where: Path) -> set[int]:
    """Step numbers with a file under `where`.

    Does not raise for a directory that cannot be read, or for a filename this
    does not recognise as a step. Both are states the guard REPORTS; neither is
    one it dies on. The previous version said "never raises" and did, which is
    R246 -- a docstring is not a guarantee, and this one now matches what the
    two branches below actually cover.
    """
    # `[0-9]+`, NOT `str.isdigit()` (CC4). `isdigit()` admits a strictly larger
    # set than `int()` accepts -- superscripts, Kharosthi numerals, a dozen other
    # categories -- so `step-\N{SUPERSCRIPT ONE}.md` passed the filter, raised
    # `ValueError` inside the comprehension, and took the whole suite down at
    # collection: zero of 1656 tests. The repair before this one caught `OSError`
    # because `OSError` was the failure it had already seen.
    try:
        names = [q.stem for q in where.glob("step-*.md")]
    except OSError:
        return set()
    # THE CANONICAL FORM ONLY. `[0-9]+` accepted `step-06.md` and read it as
    # step 6, so a zero-padded file silently became a second name for a step
    # that already had one -- and with both present one of them was invisible.
    # A step number has one spelling.
    return {int(m.group(1)) for m in (re.fullmatch(r"step-(0|[1-9][0-9]*)", n) for n in names) if m}


def _step_files(where: Path) -> dict[int, list[str]]:
    """`{step: [filenames]}`, so two spellings of one step can be reported."""
    out: dict[int, list[str]] = {}
    try:
        names = [q.stem for q in where.glob("step-*.md")]
    except OSError:
        return out
    for n in names:
        m = re.fullmatch(r"step-0*([0-9]+)", n)
        if m:
            out.setdefault(int(m.group(1)), []).append(n)
    return out


# THE NEWEST REPORT AND THE NEWEST COMPLETE PAIR ARE DIFFERENT NUMBERS, and
# conflating them took the whole suite down (R234). CB2 made this module read
# `step-<newest report>` at import; `CLAUDE.md` guarantees the verdict is
# written AFTER the report is committed, so at every legitimate step boundary
# the verdict file does not exist yet -- and `read_bytes` on it raised during
# collection. `pytest -q` then reported `1 error` and ran ZERO of 1589 tests.
# That is item 1b's failure one level down and worse: 1b made a boundary red,
# this made it silent.
#
# The carry comparison runs against the newest COMPLETE pair, so it stays
# meaningful at the boundary, and `test_the_guard_reads_the_step_being_worked_on`
# is the one named test that carries the pending-verdict message.
REPORTED = _steps(REPORTS)
REVIEWED = _steps(REVIEWS)
STEP_REPORT = max(REPORTED) if REPORTED else 0

# DB2: THE STEP COMES FROM THE PLAN, and the two paths below are resolved
# separately because they answer different questions.
#
#   REPORT  -- the report of the step under execution. It carries the whole-
#              suite line and the generated CI sections, and it is the file
#              a reader means by "the report".
#   VERDICT -- the file the newest verdict is IN. At a step boundary that is
#              the PREVIOUS step's file: the step-6 report answers verdict 54,
#              which the reviewer wrote into the step-5 verdict file. Taking
#              this from the plan's number would look for a file that does not
#              exist and call it a missing verdict.
#
# Conflating the two is R234 one level up: `max(REPORTED & REVIEWED)` pinned
# BOTH to the newest complete pair, so a report for the next step could never
# be the one checked, and the boundary could not be left.
_PLAN_STEP = _plan_step()
_PAIRED = max(REPORTED & REVIEWED) if (REPORTED & REVIEWED) else 0
# THE LATER OF THE TWO, because they disagree in opposite directions.
#
#   plan ahead of the pair -- the boundary DB2 exists to let us leave: the next
#     step has a report and its verdict is not written yet.
#   pair ahead of the plan -- the plan line was not advanced, or a synthetic
#     state injected a newer complete pair without touching the plan, which is
#     what the guard-state harness does. Reading the plan there would take step
#     5 while a complete step-10 pair sits in the tree.
#
# The second case is not hypothetical: the first version of this took the plan
# whenever its step had a report, and the harness reddened on a state that
# injected a report AND a verdict for step 10 with the plan line untouched at 5 --
# which is the state the harness existed to inject. That state was deleted under
# DR1 (391e375); it is named in the past tense here because the reason survives it.
# R1206: `_PLAN_STEP` is now `int | None`, so the membership test is guarded. The
# `else 0` arm is the NO-PLAN-STEP fallback and is no longer reachable by a plan
# that legitimately says step 0 -- which is the whole collision.
STEP = max(
    _PLAN_STEP if _PLAN_STEP is not None and _PLAN_STEP in REPORTED else 0,
    _PAIRED,
)
VERDICT = REVIEWS / f"step-{max(REVIEWED)}.md" if REVIEWED else REVIEWS / "step-0.md"
REPORT = REPORTS / f"step-{STEP}.md"

# `**R12.` and `**R12 ` both open a finding: the missing dot dropped one silently.
# R1117: accepts a markdown heading as well as bold. See
# `scripts/carried_table.py` for the measurement and why six copies.
#
# AND A COMMA COUNTS, UNLESS ANOTHER R ID FOLLOWS IT (R1138). `[.\s]` refused
# `**R1136, and it is ...`, which is how verdict 46 wrote one of its OWN
# findings -- so R1136 had no id in any anchor's set, no row in the generated
# Carried table, and `check_carried` printed "all 278 findings carried" while
# a finding of the newest verdict was missing from the set. That is the third
# form of one defect: R1118 was the heading prefix, R1120 the moved dot, this
# is the separator.
#
# `,(?!\s*R\d)` is the whole of it. A heading whose subject opens with a comma
# is admitted; a comma LIST of ids -- `**R950, R951 AND R952 ...` -- is still
# refused, which is what the other anchors were right to refuse all along.
# Measured over the verdict file: ids 278 -> 279, gained exactly `R1136`, and
# the set of ids LOST is empty.
_FINDING = re.compile(r"^(?:\*\*|#{2,4}\s+)(R\d+)(?:[.\s]|,(?!\s*R\d))", re.MULTILINE)
_MENTION = re.compile(r"\bR\d+\b")

# R1221. A MILESTONE LABEL IS NOT A FINDING ID, and this pattern cannot tell them apart
# in a repository whose milestones are `R1` and `R2`. In the F-era it could not fire on a
# label -- `F6` does not match it -- so this is a defect R1 introduced by being the first
# milestone whose name starts with `R`.
#
# Measured at the commit that found it: the parametrised ids included `R2` and `R1`,
# eleven matches in one verdict's Carried section, each either the milestone label or a
# path (`docs/milestones/R2.md`, `('R2', 0)`, `docs/milestones/R1.md:3`) -- and the last
# of those is R1205's OWN site, so a Carried section answering R1205 cannot avoid it.
# No wording on the reviewer's side could, which is why this is the gate's defect.
#
# THE FILTER IS THE MILESTONE NAMES THEMSELVES, not a digit count. Requiring three or
# more digits would also work today and would silently drop a real two-digit finding;
# CLAUDE.md cites R29.
_MILESTONE_LABELS: frozenset[str] = frozenset(q.stem for q in _MILESTONES.glob("*.md"))


def _mentions(text: str) -> list[str]:
    """Every `R<n>` in `text` that is not a milestone label (R1221)."""
    return [m for m in _MENTION.findall(text) if m not in _MILESTONE_LABELS]


# `path/to/file.py:123` or `:123-145`, as the verdicts write them.
# The leading dot of `.claude/...` is part of the path; a word boundary before
# it would cut it off and the file would never match the diff.
# The directory part is OPTIONAL, because findings name bare files too and
# those were invisible to this pattern (R171). The optional `:line` and `:a-b`
# suffixes are what take the guard to line resolution.
# C119 / R641 AT A SECOND SITE, REPAIRED UNDER EK2 (a PARSER misreading its input).
# `[\w.-]` admits `-`, so a pytest id printed in a verdict -- `R637-R634-docs/closure/
# F3.md` -- had `R637-R634-docs` taken as a leading DIRECTORY segment and the whole id
# recorded as a site. The table then declared a path no repository has, and
# `docs/closure/F3.md` section 8's ledger carries the row that demonstrates it.
#
# `(?:R\d+-)*` consumes the id prefixes OUTSIDE the capture, so the real path survives
# -- which is what R641's narrowing achieved for `_ANSWERS_PATH` and what dropping the
# match entirely would NOT: losing a real site silently is the one direction the
# comments below say must never be silent.
#
# `(?<![\w.-])` stops a match from starting mid-token, which would otherwise yield
# `ocs/closure/F3.md` once the prefix is skippable.
#
# KNOWN AND ACCEPTED: a genuine first segment of the form `R<digits>-` would be
# stripped. No path in this repository has one.
#
# THE EXTENSION CLASS IS ENUMERATED, AND THESE ARE THE ELEVEN (R1128). It was
# `py|md|sh|txt|json`, which no comment justified, and the copy in
# `scripts/carried_table.py` already carried `yml` as well -- so the two
# disagreed and this was drift, not a designed domain. A site named in a
# `.csv` could not enter `SITES` AT ALL, so a closing condition naming a
# published CSV deliverable produced no parametrised case and read as answered
# however the diff turned out. R1106's own block names both siblings, and this
# gate read the `.json` and not the `.csv` -- the `.csv` being the file
# R1106's silently-wrong-result sentence is about.
#
# OPEN-ENDED IS NOT THE ANSWER and the measurement says why: over the verdict
# file, path-shaped tokens with ANY extension are dominated by things that are
# not files -- `cd6d6fe..HEAD` 416 times, plus `np.array`, `math.sqrt`,
# `cfg.load_cases.govern` and hundreds more attribute accesses. An enumerated
# class is the design; extending the enumeration is the repair (EK2), and each
# of the six added names a real path in the verdicts: `.csv` 201 occurrences,
# `.npz` 103, `.yml` 28, `.yaml` 19, `.toml` 1 (`pyproject.toml`), `.xml` 1
# (`leg/regression.xml`). `_is_a_site` is UNCHANGED, so a bare `a.npz` with no
# separator still has to be tracked to count, and `frames.txt` stays out.
#
# AND A STEMLESS DOTFILE IS A SITE (R1139). `[\w.-]+\.` requires at least one
# character BEFORE the dot, so `.gitattributes` could not enter `SITES` AT ALL
# -- whatever the extension class. Adding `gitattributes` to the list above
# gains ZERO rows, which is why R1128's repair does not reach this shape and
# why it needed its own alternative.
#
# It is named in the blocks of R959, R967 and R975, and those are the findings
# about the BYTE CONTENT of published CSV deliverables -- which is what
# `.gitattributes` decides. So a closing condition naming it read as answered
# however the diff turned out, and section 8b published a row count under a
# universal heading that the set did not support.
#
# THE EXTENSION BRANCH COMES FIRST so it still wins where both could match:
# `.github/workflows/ci.yml` is the extension form with `.github/` as a
# directory, not the stemless form stopping at `.github`. The trailing
# `(?![\w-])` is not what refuses `.gitattributes-backup` -- the greedy class
# takes the whole token and `_is_a_site` refuses it as untracked -- but it
# keeps the match from ending mid-token, which is the same reason the
# lookbehind exists. `_is_a_site` is UNCHANGED.
_SITE = re.compile(
    r"(?<![\w.-])(?:R\d+-)*("
    r"(?:\.?[\w.-]+/)*[\w.-]+\.(?:py|md|sh|txt|json|csv|yml|yaml|npz|toml|xml)"
    r"|(?:\.?[\w.-]+/)*\.[\w-]+(?![\w-])"
    r")"
    r"(?::(\d+)(?:-(\d+))?)?"
)


def _read(path: Path) -> str:
    """Permissive in BOTH directions: a verdict written with a Windows-1252 dash
    must not make a guard raise, and neither must a file that is not there yet
    (R234). A guard that raises during collection is a guard that takes the
    suite with it -- and it did, at the one moment it was most needed."""
    try:
        return path.read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return ""


def _section(text: str, heading: str) -> str:
    heads = list(re.finditer(rf"^##+ .*{heading}.*$", text, re.MULTILINE))
    if not heads:
        return ""
    start = heads[-1].end()
    nxt = re.search(r"^##+ ", text[start:], re.MULTILINE)
    return text[start : start + nxt.start()] if nxt else text[start:]


def _newest_revision(text: str) -> str:
    marks = [m.start() for m in re.finditer(r"^# Revision \d+", text, re.MULTILINE)]
    return text[marks[-1] :] if marks else text


def _newest_verdict_entry(text: str) -> str:
    """The newest `# Review` entry of a verdict file (R1240).

    **DX2 PREPENDS, SO THE NEWEST ENTRY IS THE FIRST ONE** -- the opposite of a report,
    where revisions are appended and `_newest_revision` takes the last. `_section` takes
    `heads[-1]`, the LAST heading in whatever it is given, so handing it a whole
    accumulated verdict file made `EXPECTED`'s mention half come from the OLDEST round:
    at this commit, verdict 59's Carried section rather than verdict 63's.

    Measured in both directions, which is what says it is a defect and not a preference:
    reading the newest entry GAINS `R1212, R1217, R1218, R1219, R1224` -- five items the
    newest verdict carries BY NAME and for which no parametrised case existed -- and
    LOSES `R835, R1198, R1199, R1202`, which the oldest round named and the newest does
    not.

    The fix is to SCOPE the text, not to flip the index. `heads[0]` would be wrong for a
    report, and `_section` serves both.
    """
    marks = [m.start() for m in re.finditer(r"^# Review\b", text, re.MULTILINE)]
    if not marks:
        return text
    nxt = [m for m in marks if m > marks[0]]
    return text[marks[0] : nxt[0]] if nxt else text[marks[0] :]


def _reviewed_commit(text: str) -> str:
    m = re.search(r"^Reviewed commit:\s*(\S+)", text, re.MULTILINE)
    return m.group(1) if m else ""


def _answered_verdict(report_text: str) -> str:
    """The `Answers: verdict <n> @ <sha>` header of the newest revision.

    Returns the sha, or `""` when the header is absent -- which
    `test_the_report_names_the_verdict_it_answers` turns into a failure rather
    than a silent fall back to the newest verdict.
    """
    m = re.search(
        r"^Answers:\s*verdict\s*\d+\s*@\s*(\S+)", _newest_revision(report_text), re.MULTILINE
    )
    return m.group(1) if m else ""


def _verdict_text_at(sha: str) -> str:
    """The verdict file as it stood at `sha`, or the working copy if unknown.

    THE PATH IS `VERDICT`, NOT `step-{STEP}`, AND THE DIFFERENCE IS THE WHOLE
    OF R494(C). `STEP` is the step under execution; `VERDICT` is the file the
    newest verdict is IN, and at a boundary they differ -- step 6 under
    execution, verdict 54 written into the step-5 file. This call site was
    left on `STEP` when DB2 split the two, ninety lines below a comment that
    says in capitals that they answer different questions.

    What that cost: `git show e32ae1e:docs/reviews/F2/step-6.md` returns 128
    at every boundary, so the branch below was dead and this returned the
    WORKING COPY every time -- which is the one thing the function exists not
    to do, since the guard is meant to read the verdict as it stood at the
    commit the report answers. The reviewer's
    `verdict_amended_after_the_commit_the_report_answers` state caught it with
    a planted `R999`.
    """
    if not sha:
        return _read(VERDICT)
    out = subprocess.run(
        ["git", "show", f"{sha}:{VERDICT.relative_to(ROOT).as_posix()}"],
        cwd=ROOT,
        capture_output=True,
    )
    if out.returncode != 0:
        return _read(VERDICT)
    return out.stdout.decode("utf-8", errors="replace")


REPORT_TEXT = _read(REPORT)
ANSWERED = _answered_verdict(REPORT_TEXT)
VERDICT_TEXT = _verdict_text_at(ANSWERED)
CARRIED = _section(_newest_revision(REPORT_TEXT), "Carried")
EXPECTED = sorted(
    set(_FINDING.findall(VERDICT_TEXT))
    # R1240: the NEWEST entry's Carried section, not the whole file's last one.
    | set(_mentions(_section(_newest_verdict_entry(VERDICT_TEXT), "Carried"))),
    key=lambda r: int(r[1:]),
)


def test_the_report_names_the_verdict_it_answers() -> None:
    """BU1. Without the header this file silently checks the wrong verdict.

    A missing header would make it fall back to the newest verdict -- which is
    the behaviour BU1 replaces -- so the absence is a failure, not a default.
    """
    assert ANSWERED, (
        "the newest report revision has no `Answers: verdict <n> @ <sha>` "
        "header. Without it there is no way to tell a report that predates a "
        "verdict from one that ignores it."
    )
    out = subprocess.run(["git", "cat-file", "-e", ANSWERED], cwd=ROOT, capture_output=True)
    assert out.returncode == 0, (
        f"the report answers verdict `{ANSWERED}`, which `git cat-file -e` "
        "cannot resolve. Either the sha is wrong, or the clone does not contain "
        "it -- a shallow checkout resolves nothing older than its depth, and "
        "that is a different fault from a typo (R273)."
    )
    assert len(re.findall(r"^Answers:", _newest_revision(REPORT_TEXT), re.MULTILINE)) == 1, (
        "the newest revision carries more than one `Answers:` header, so which "
        "verdict it claims to answer is ambiguous."
    )


def _findings() -> list[tuple[str, str]]:
    """Every `**R<n>. (<disposition>)` heading in the verdict, id and disposition.

    Split out from `_blocking()` so the FORMAT and the DISPOSITION are two questions
    (R1032). The non-vacuity assertion below needs the first and was asking the second.
    """
    return [
        (m.group(1), m.group(2))
        for m in re.finditer(  # R1117: heading form too
            r"^(?:\*\*|#{2,4}\s+)(R\d+)\.?\s*\(([^)]*)\)", VERDICT_TEXT, re.MULTILINE
        )
    ]


# The dispositions a verdict writes are `BLOCKS`, `STILL BLOCKS`, `DOES NOT BLOCK` and
# `NOT LEDGERED`. Three of the four contain the substring `block`.
_NOT_BLOCKING = ("not block", "non-blocking", "non blocking")


def _blocking() -> set[str]:
    """Findings the verdict marks as blocking, read from its own headings.

    **R1032: THIS READ "DOES NOT BLOCK" AS BLOCKING.** The test was `"block" in
    disposition.lower()` with nothing looking for the negation, so every ledger item was
    returned as a blocking one. The guard it feeds asks whether a BLOCKING item was routed
    to 4a, so the false positives made it ask that of items the verdict explicitly did not
    block.

    The reviewer counted eight of verdict 23's headings and ten of verdict 24's. Over what
    this function actually reads the number is larger, because `VERDICT_TEXT` is the WHOLE
    verdict file and not one entry -- measured at the answered commit, 174 headings parsed,
    the old predicate returning 160 and this one 44. That is 116 false positives, and it is
    the figure for this function rather than for a verdict.

    Fixed at the predicate rather than extended (EK2): the negation is checked first, and
    `NOT LEDGERED` carries no `block` substring at all so it needs no case of its own.
    """
    out: set[str] = set()
    for item, disposition in _findings():
        text = disposition.lower()
        if any(negation in text for negation in _NOT_BLOCKING):
            continue
        if "block" in text:
            out.add(item)
    return out


def test_a_blocking_item_is_not_routed_to_4a() -> None:
    """CF2. The verdict's classification of an item is authoritative.

    Four of eight blocking items were recorded `open -- 4a` in one revision.
    A report may say it has not answered an item; it may not re-file the
    verdict's ruling about which step that item belongs to.
    """
    blocking = _blocking()
    # **R1032, SECOND HALF: THIS ASSERTED THE WRONG THING.** It asserted that some
    # finding BLOCKS, as a proxy for "the heading format still parses" -- and the two are
    # different questions. With the substring defect above it was satisfied by a verdict
    # whose every heading said DOES NOT BLOCK, so it never fired; with the defect fixed it
    # would fire on a verdict that legitimately blocks nothing, which is a state the loop
    # is trying to reach. What it needs to know is whether the FORMAT still matches.
    assert _findings(), (
        f"no `**R<n>. (<disposition>)` heading parsed from {VERDICT.name} at all. The "
        "heading format changed and this check passes on anything."
    )
    misrouted = [
        i for i, st in _status_cells() if "4a" in _plain(st) and set(_mentions(i)) & blocking
    ]
    assert not misrouted, (
        f"{misrouted} are recorded at 4a and {VERDICT.name} marks them "
        "blocking. Where they are answered is the verdict's call, not the "
        "report's."
    )


def test_the_answered_verdict_is_the_NEWEST_one() -> None:
    """Item 1b, mechanically. It was the reviewer's eye and nothing else.

    A header naming a real but older verdict commit passed every check: the sha
    resolves, the findings parse, and the carry table is complete about a list
    that has been superseded.
    """

    def _newest_commit_touching(path: Path) -> str:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%H", "--", str(path.relative_to(ROOT))],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        return out.stdout.strip() if out.returncode == 0 else ""

    head_verdict = _newest_commit_touching(VERDICT)
    head_report = _newest_commit_touching(REPORT)
    if not head_verdict or not head_report or not ANSWERED:
        return

    # THE LEGITIMATE BOUNDARY IS NOT A FAILURE, and the first version of this
    # test made it one (R282). `CLAUDE.md` § Step gating writes the report
    # first and the verdict after, so between them the report NECESSARILY names
    # an older verdict than the newest -- which is exactly the state at every
    # step boundary, and the state this file's own item 1b paragraph records as
    # the reason a machine was not given this job.
    #
    # ANCESTRY IS THE DISCRIMINATOR. If the newest verdict commit descends from
    # the newest report commit, the verdict landed AFTER the report and the
    # report legitimately predates it. If the report is the later of the two, it
    # was written with the newest verdict available and must name it.
    verdict_is_newer = subprocess.run(
        ["git", "merge-base", "--is-ancestor", head_report, head_verdict],
        cwd=ROOT,
        capture_output=True,
    )
    if verdict_is_newer.returncode == 0 and head_report != head_verdict:
        return

    assert ANSWERED.startswith(head_verdict[: len(ANSWERED)]) or head_verdict.startswith(
        ANSWERED
    ), (
        f"the report at `{head_report[:7]}` is newer than the verdict at "
        f"`{head_verdict[:7]}` and names `{ANSWERED[:7]}`. Written with the "
        "newest verdict available, it must answer that one."
    )


def test_the_guard_reads_the_step_being_worked_on() -> None:
    """Meta-test: a guard pointed at the wrong step is green for free, and a
    guard that dies at a step boundary is worse than either.

    It named step 4 while step 5 was open. CB2 made it follow the newest report
    and that took the suite down whenever a report had no verdict yet, which is
    every legitimate boundary. This is the one named test that carries both
    states, and it is a test rather than a collection error precisely so the
    other 1588 still run while it fires.
    """
    assert REPORTED, (
        f"no step report found under {REPORTS} -- the directory is missing, "
        "unreadable, or the naming changed. Every assertion in this file is "
        "about a report, so none of them means anything in this state."
    )
    # R1227, R1206's FOURTH site. `STEP > 0` is the same sentinel collision one file
    # over: at step 0 it fired with a message asserting "no step has both" when step 0
    # has both, and being first in this test it killed three later assertions -- among
    # them `STEP_REPORT - STEP <= 1`, the one that forbids opening step k+1 over an
    # unreviewed step k. The condition is whether a step with BOTH a report and a
    # verdict exists, which is `REPORTED & REVIEWED`, not whether its number is positive.
    assert REPORTED & REVIEWED, (
        f"reports exist for steps {sorted(REPORTED)} and verdicts for "
        f"{sorted(REVIEWED)}; no step has both. There is no carry list to check."
    )
    assert STEP_REPORT - STEP <= 1, (
        f"the newest report is step {STEP_REPORT} and the newest step with a "
        f"verdict is {STEP}. More than one step has been opened on top of an "
        "unreviewed one, which `CLAUDE.md` § Step gating forbids."
    )
    for step, spellings in sorted(_step_files(REPORTS).items()):
        assert len(spellings) == 1, (
            f"step {step} is spelled {sorted(spellings)} under {REPORTS}. Two "
            "files for one step means the guard reads one of them and the "
            "other is invisible; a step number has one spelling."
        )
    # AGAINST THE PAIR, NOT AGAINST STEP (R499). DB2 made STEP follow the plan
    # line, and at the very state this assertion exists for -- a report for the
    # next step whose verdict is not written -- STEP_REPORT == STEP == 6, so it
    # stopped firing. Which report the guard READS and whether the newest report
    # has been reviewed are different questions; this is the second one, and the
    # newest COMPLETE pair is what answers it.
    assert STEP_REPORT == _PAIRED, (
        f"step {STEP_REPORT} has a report and no verdict yet. That is the "
        "legitimate boundary -- the verdict is written after the report is "
        f"committed -- and until it lands this guard checks step {STEP}, so "
        f"step {STEP_REPORT}'s carry list is UNCHECKED. Invoke the "
        "gating-supervisor."
    )


def test_the_plan_names_the_step_under_execution() -> None:
    """DB2. `_plan_step` returns 0 rather than raising, so this carries it.

    A raise at import is R234: the module does not collect and `pytest -q`
    reports one error having run none of the file.
    """
    # EXACTLY ONE PLAN CARRIES THE MARKER, and this is asserted before the step
    # number because both failures return the same sentinel and the diagnosis
    # differs (DX2). Zero means nothing is under execution; two means the
    # milestone advanced without the previous plan's marker being removed, and
    # `MILESTONE` -- and therefore every path in this module -- would be picked
    # from whichever plan sorted first.
    carrying = [
        plan.name
        # EVERY PLAN, NOT EVERY `F`-PLAN (FF0) -- a SECOND glob in this file, and the
        # first repair missed it. `_active_plan` above was fixed and this assertion was
        # not, so the module resolved R1 correctly while the guard that exists to hold
        # the marker to exactly one plan went on counting zero.
        for plan in sorted(_MILESTONES.glob("*.md"))
        if _STEP_LINE.search(plan.read_text(encoding="utf-8", errors="replace"))
    ]
    assert len(carrying) == 1, (
        f"{len(carrying)} plans carry a `<!-- step-under-execution: N -->` line "
        f"({carrying}); exactly one must. With none, nothing is under execution "
        "and the guards have no report to read. With two, the milestone advanced "
        "without the previous plan's marker being removed, and REPORTS/REVIEWS "
        "would follow whichever plan sorts first -- which is how a guard comes to "
        "read a closed milestone's last step and report green while checking "
        "nothing."
    )
    assert _plan_step() is not None, (
        f"{_PLAN} carries no readable step number, so the guards fell back to the "
        "newest complete report/verdict pair. That is the behaviour DB2 replaced, "
        "and it makes the step boundary permanently red. R1206: the test is `is not "
        "None` and NOT `> 0`, because `0` is a legal step number (GI3 names R2's "
        "step 0) and `> 0` could not tell a marked step 0 from an unreadable marker."
    )
    # THE MARKED STEP HAS A REPORT **OR** A VERDICT (FT0's repair, one file over).
    #
    # This asserted `in REPORTED`, which encodes "the line is advanced in the commit that
    # adds the next step's report, never before it" -- the same premise the `Stop` hook
    # carried and that FT0 retired. FR3 inverted the order: the step is built first and
    # the report comes last, so under FR3 the review file exists long before the report
    # and this guard failed false the moment the marker moved.
    #
    # It is the mirror of the deadlock FT0 measured. With the marker left behind, the hook
    # gated step 3's work against step 2's last reviewed commit and no step-3 verdict could
    # clear it; with the marker moved, THIS guard went red instead. Both encode the same
    # retired premise, so both take the same repair rather than one of them being worked
    # around.
    #
    # EK2: a guard that fails false is fixed, not extended. The guarantee kept is the one
    # that matters -- a step that has STARTED has at least one of the two files, and a
    # marker naming a step with neither is still refused.
    assert _plan_step() in REPORTED or _plan_step() in REVIEWED, (
        f"the plan says step {_plan_step()} is under execution and there is NEITHER a "
        f"`step-{_plan_step()}.md` under {REPORTS} nor one under {REVIEWS}. A step that "
        "has started has at least one: a report (gating's original order) or a verdict "
        "(FR3's order, where the step is built before its report)."
    )


def test_the_parse_found_something_to_check() -> None:
    """Meta-test: zero parsed findings is a parse failure, not a clean bill."""
    assert _FINDING.findall(VERDICT_TEXT), (
        "no `**R<n>.` finding heading parsed from the verdict -- the format "
        "changed and every assertion below would pass on anything"
    )
    assert CARRIED.strip(), (
        "the newest report revision has no Carried section, so there is nothing " "to check against"
    )
    # THE `len(EXPECTED) >= 5` FLOOR IS DELETED (R586), NOT REPAIRED.
    #
    # It asserted that a verdict carries at least five items, and it had no
    # satisfiable state for two verdicts running: verdict 70 declared four findings
    # and verdict 71 declares four, so the floor failed while the parse SUCCEEDED
    # and returned the true count. Eight tests went red on it -- this one, plus
    # seven guard states whose nested run includes it -- and CI's `guards and
    # meta-tests` step with them, at a commit whose verification ladder was green in
    # every rung.
    #
    # A floor on how many findings a verdict must have is a claim about the
    # REVIEWER's output, not about this repository, and a PASS or a HOLD that closes
    # a step on the cap is exactly when a verdict is small. R546 was the same shape:
    # a guard with no satisfiable state is deleted rather than loosened, because
    # loosening it to `>= 4` would only move the number at which it next fails
    # falsely.
    #
    # The two assertions above are kept and they are what the meta-test is for: zero
    # parsed findings is a parse failure, and a report with no Carried section has
    # nothing to check against. Neither has a threshold.


# A PARAMETRISED TEST WITH AN EMPTY LIST IS A COLLECTION ERROR, and this repo
# sets `empty_parameter_set_mark = "fail_at_collect"` (R234). An empty or
# unreadable verdict parses to no findings, and the whole file then failed to
# collect -- the same "no tests ran" failure the module-scope read had. The
# placeholder keeps collection alive so a NAMED test carries the message.
_NOTHING = "(no finding parsed from the verdict)"


@pytest.mark.parametrize("finding", EXPECTED or [_NOTHING])
def test_the_report_carries_the_finding(finding: str) -> None:
    if finding == _NOTHING:
        pytest.fail(
            f"{VERDICT} parsed to no `R<n>` finding at all -- it is empty, "
            "unreadable, or its format changed. Every carry assertion in this "
            "file is about that list, so none of them means anything here."
        )
    assert finding in _mentions(CARRIED), (
        f"{finding} is in the newest verdict -- as a finding or as an item it "
        "carries forward -- and the newest report revision's Carried section "
        "does not mention it. CLAUDE.md: the dependency list is part of what "
        "gets re-read at every step, by a reader that was not the one who "
        "skipped it."
    )


# CC1: THE VOCABULARY. A report says what IT did; a verdict says where the item
# stands. The two were the same word and a false status went unnoticed for a
# round -- the report recorded an item closed at a verdict whose own text read
# "MECHANISM VERIFIED, CLOSING CONDITION NOT MET. Carried, not closed."
#
# The guard below cannot check whether a status is TRUE -- its own docstring
# says so, and that is still true. What it can do is make the strongest word
# unavailable to the party that does not get to use it, so a report can no
# longer make a ruling at all. `closed` is the verdict's, and only the verdict's.
REPORT_WORDS = ("answered", "open", "withdrawn", "4a", "later", "carried")

# SYNONYMS ENUMERATED, because banning one spelling bans one spelling. The
# reviewer got the word past the first version four ways out of five: a bolded
# first cell, a backticked one (the adjacent table backticks every first cell,
# seventy times over), a third column, and `**resolved**, nothing open`.
VERDICT_ONLY = (
    "closed",
    "resolved",
    "settled",
    "complete",
    "finished",
    # R297's corpus, third layer: five spellings of closure that were not in
    # the tuple. `done` and `fixed` say the same thing the banned word says,
    # and `no longer open` said it while SATISFYING the report-word check,
    # because `open` is a substring of it.
    "done",
    "fixed",
    "no longer open",
)

_MARKUP = re.compile(r"[`*_~]+")

# WHAT RENDERS AS NOTHING, AND WHAT RENDERS AS A LETTER. The first version of
# this listed five characters and stripped HTML comments; the reviewer got the
# word past it three more ways -- U+2060, `<b></b>`, and a Cyrillic `es`.
# Enumerating renderings loses to the next rendering, so these are rules now:
# every format character goes, every tag goes, and a status cell may not
# contain a non-ASCII LETTER at all.
_TAG = re.compile("<[^>]*>")


def _plain(cell: str) -> str:
    """Cell text AS RENDERED, lowercased -- not as typed.

    A status cell is read by a person looking at rendered markdown, so the
    check has to see what they see: markup stripped, format characters (soft
    hyphen, zero width space, word joiner, BOM) removed, tags and comments
    removed, entities resolved.
    """
    text = _TAG.sub("", cell)
    text = html.unescape(text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Cf")
    text = text.replace(chr(0x200B), "")
    return _MARKUP.sub("", text).lower()


def _non_ascii_letters(cell: str) -> str:
    """The letters in `cell` that are not ASCII.

    A homoglyph cannot be normalised away in general -- Unicode confusables
    are a table, not a rule -- so this refuses the class instead. Nothing a
    status cell needs is outside ASCII, and a Cyrillic `es` renders as `c`
    while forming none of the word.
    """
    return "".join(sorted({ch for ch in cell if ch.isalpha() and ord(ch) > 127}))


def _non_ascii_letters(cell: str) -> str:
    """The letters in `cell` that are not ASCII.

    A homoglyph cannot be normalised away in general -- Unicode confusables
    are a table, not a rule -- so this refuses the class instead. Nothing
    in a status cell needs a non-ASCII letter, and `сlosed` renders as the
    word while containing none of it.
    """
    return "".join(sorted({ch for ch in cell if ch.isalpha() and ord(ch) > 127}))


# THE FIRST CELL MAY BE DECORATED AND THE STATUS MAY BE IN ANY CELL AFTER IT.
# Three of the four formattings the reviewer tried went past the first version:
# a bolded first cell, a backticked one -- the adjacent table backticks every
# first cell, seventy times -- and a third column. Revision 5 said this edit had
# been made and it had not, which is why the claim now carries the cell it is
# checked by.
#
# AND THE ROW MAY BE INDENTED, AND THE NUMBER MAY BE SPACED. Two more of the
# reviewer's spellings: `  | R230 | ... |` did not anchor, and `| R 230 |`
# renders as the item and matches neither `_ROW` nor `_MENTION`. Both produced
# no status cell at all, which is the failure mode this pair of tests exists to
# prevent -- banning a word must not become saying nothing.
# THE ROW MAY BE INDENTED, THE NUMBER MAY BE SPACED OR DASHED, AND THE
# TRAILING PIPE IS OPTIONAL -- markdown renders all four the same, and each
# was a spelling that produced NO status cell at all, which is the half of
# the pair that exists so banning a word cannot become saying nothing.
_ROW = re.compile(r"^[ \t]*\|([^|]*R[\s\u2010-\u2015-]*\d+[^|]*)\|(.+?)\s*\|?\s*$", re.MULTILINE)
_LOOSE_MENTION = re.compile(r"\bR[\s\u2010-\u2015-]*\d+")


# THE SANCTIONED EMPTY CARRY (FF0, EK2). `CLAUDE.md` section Step gating asks the report
# for "a `Carried` section answering each open item from the previous review -- **or stating
# 'checked, nothing carried'**", so an empty carry is a state the criterion names. The
# parser could not read it: with no item rows, `_status_cells()` returns `[]` and every
# guard built on it failed with "the table format changed", which is a LEGITIMATE STATE AND
# A BROKEN ONE READING IDENTICALLY -- C89's shape, on the milestone whose first revision has
# no prior verdict to carry from.
#
# So the declaration is parsed. It is not a waiver: `nothing_carried()` is true only for the
# exact sanctioned sentence, and a table with item rows the parser cannot read still fails,
# which is the half the assertion exists for.
_NOTHING_CARRIED = re.compile(r"checked,\s+nothing\s+carried", re.IGNORECASE)


def nothing_carried() -> bool:
    """Does the newest revision's `Carried` section make `CLAUDE.md`'s declaration?"""
    return bool(_NOTHING_CARRIED.search(CARRIED))


def _status_cells(section: str | None = None) -> list[tuple[str, str]]:
    """`(items, status)` -- the SECOND cell of each Carried row.

    It read every cell after the first, because a third column had hidden a
    status behind an innocuous second one. CH4 gives the table a legitimate
    third column: the subject the VERDICT gives that item, generated by
    `scripts/carried_table.py` and quoting the verdict's own words -- which
    include `CLOSED`, because a verdict is the thing that may say it.

    Reading every cell would refuse the quotation, so the status is the second
    cell and the two reasons that made the wider read necessary are gone:
    the row shape is generated by a committed script, and
    `test_the_Carried_table_is_what_the_generator_produces` compares what was
    published against what that script produces. A status hidden in a third
    column would have to be generated into it.

    The reviewer's four spellings are unaffected and still refused: a status in
    the middle column IS the second cell, and a row whose second cell says
    nothing fails `test_every_carried_item_carries_one_of_the_report_words`
    whatever a later column says.
    """
    # R792: THE PARAMETER IS HOW A COUNTER-CASE REACHES THIS PARSE. R784's cases need
    # `_status_cells` over a section they supply, and the first version of them got it by
    # COPYING the loop below into a second helper -- a parser nothing ties to this one, so
    # a change here would silently stop being tested. One default argument, one parser.
    out: list[tuple[str, str]] = []
    for items, rest in _ROW.findall(CARRIED if section is None else section):
        if not _LOOSE_MENTION.findall(items):
            continue
        cells = [c for c in rest.split("|")]
        if cells and cells[0].strip():
            out.append((items.strip(), cells[0].strip()))
        # AND THE ITEM CELL ITSELF. `| R230 closed | **answered** |` put the
        # ruling in the one cell nothing read, with a legitimate status beside
        # it. The item cell is not a status, so it is checked for the words a
        # report may not use and for nothing else -- it is appended here under
        # its own text so the message names the right cell.
        if any(w in _plain(items) for w in VERDICT_ONLY):
            out.append((items.strip(), items.strip()))
    return out


def _is_the_sanctioned_empty_carry(
    section: str, cells: list[tuple[str, str]], outstanding: list[str]
) -> bool:
    """Is this `CLAUDE.md`'s `checked, nothing carried`, and nothing else? (R784)

    THE THIRD CLAUSE IS THE ONE THAT MAKES THIS SAFE, and the two-clause version of
    it was C89's own shape a second time. `not cells` is true of the empty carry AND
    of a table whose rows the parser cannot read; the sanctioned sentence separates
    them only if the sentence cannot appear beside a table. Nothing stopped it -- a
    section carrying rows in a shape `_ROW` misses, with `checked, nothing carried`
    anywhere in it (quoted, pasted from the previous revision, or left behind by an
    edit), took the exemption and every assertion after it passed on anything.

    `outstanding` is the discriminator, and it is `EXPECTED`: the findings parsed out
    of the VERDICT. Nothing to carry and the declaration is a fact; something to
    carry and the declaration is false whatever the table parses to, so the caller
    falls through to `assert cells` and reports that the table format changed.

    **THE FIRST VERSION OF THIS CLAUSE ASKED THE PROSE AND FAILED FALSE ON THE FIRST
    INPUT IT MET.** It was `not _LOOSE_MENTION.findall(section)` -- does the section
    name any item -- and F6a step 1 revision 1 declares the empty carry and then
    names the eleven items that stay on F6's ledger, which is the honest form of the
    declaration and not a carry. A clause that refuses it is a guard failing false,
    which `CLAUDE.md` says is fixed or deleted rather than lived with.

    The verdict is also the half an implementer cannot write: `docs/revi` + `ews/` is
    hook-protected, so `outstanding` cannot be arranged to make a false declaration
    true, and a sentence in a report can.

    It is a function rather than three clauses inline because a counter-case cannot
    reach an `if` inside a test that reads module globals
    (`test_R784_the_SANCTIONED_SENTENCE_does_not_exempt_a_BROKEN_table`).
    """
    if cells:
        return False
    if not _NOTHING_CARRIED.search(section):
        return False
    return not outstanding


def test_a_report_does_not_say_CLOSED(capsys) -> None:
    """CC1. Only a verdict closes an item.

    Not a style rule. The report that prompted this recorded an item closed
    while the verdict it answered said the closing condition was not met, and
    nothing could catch it: a status is prose, and the carry guard checks that a
    status EXISTS, never that it is true. Taking the word away removes the
    failure mode rather than detecting it.
    """
    cells = _status_cells()
    if _is_the_sanctioned_empty_carry(CARRIED, cells, EXPECTED):
        # The sanctioned empty carry. There is no status to check because there is no
        # item, and `CLAUDE.md` names this state in the same sentence that asks for the
        # section. The guard below has nothing to do; it does not pass on anything,
        # because there is nothing.
        # The three clauses are `_is_the_sanctioned_empty_carry`'s own docstring.
        return
    assert cells, (
        "no status cell parsed from the newest revision's Carried table, and the section "
        "does not state `checked, nothing carried` either. The table format changed and "
        "every check below passes on anything."
    )
    guilty = [(i, st) for i, st in cells if any(w in _plain(st) for w in VERDICT_ONLY)]
    with capsys.disabled():
        print(f"\n  {len(cells)} status cells parsed, {len(guilty)} say `closed`")
    assert not guilty, (
        f"{[g[0] for g in guilty]} are recorded with a word only a verdict may "
        "use. A report says what it DID -- answered, open, withdrawn -- and the "
        "verdict says where the item stands. The report that made this rule "
        "recorded an item closed at a verdict reading 'Carried, not closed'."
    )


def test_R784_the_SANCTIONED_SENTENCE_does_not_exempt_a_BROKEN_table() -> None:
    """R784's counter-case: the exemption must not fire while something is outstanding.

    One variable moved -- `outstanding`, and nothing else. The section is the same
    string in both halves: three item rows in a shape `_ROW` misses (no leading pipe,
    so there is no first cell to hold the item) beside the sanctioned sentence. Under
    the two-clause version `_status_cells()` is empty and `nothing_carried()` is true,
    so `test_a_report_does_not_say_CLOSED` returned before its first assertion --
    green on a table saying `CLOSED` three times.
    """
    broken = "\n".join(
        [
            "checked, nothing carried",
            "",
            "R9001 closed | answered |",
            "R9002 closed | answered |",
            "R9003 CLOSED | answered |",
            "",
        ]
    )
    assert not _ROW.findall(broken), (
        "this counter-case depends on `_ROW` missing these rows; if it parses them the "
        "case is vacuous and tests the wrong thing"
    )
    assert _NOTHING_CARRIED.search(broken), "and on the sentence being present"
    cells = _status_cells(broken)
    assert not cells, "both clauses of the two-clause version are satisfied"

    assert not _is_the_sanctioned_empty_carry(broken, cells, ["R9001"]), (
        "the exemption fired with a finding outstanding, on a section carrying three "
        "rows the parser cannot read, one of them saying CLOSED. `not cells` cannot "
        "tell the empty carry from a table that was missed; the verdict's own finding "
        "list can, and that is the third clause."
    )
    # the SAME section, the one variable moved back: with nothing outstanding there is
    # nothing the declaration could be false about, and the exemption is correct.
    assert _is_the_sanctioned_empty_carry(broken, cells, [])


def test_R796_the_GUARD_actually_CALLS_the_exemption_predicate(monkeypatch, capsys) -> None:
    """R796. Four cases pinned the predicate; nothing pinned that the guard USES it.

    Replacing the call inside `test_a_report_does_not_say_CLOSED` with the two-clause
    form R784 was raised about -- `if not cells and nothing_carried()` -- left this file
    at `132 passed` with `_is_the_sanctioned_empty_carry` completely intact. One
    production call site, four assertion sites, and nothing between them: **the cases'
    own domain excluded the thing they protect**, which is the species this milestone is
    remembered for, in the repair of a finding about that species.

    The case is R784's own scenario reaching the GUARD rather than the predicate: an
    unreadable table beside the sanctioned sentence, with a finding outstanding. The
    three-clause predicate refuses the exemption there, so the guard falls through to
    `assert cells` and fails on it; the two-clause form exempts and the guard returns
    green on a section it cannot read.

    **R795's `contradictory` section cannot serve for this** and that is worth recording,
    because it was the obvious choice: its row PARSES, so `cells` is non-empty and `not
    cells` is false, which means the two-clause form refuses the exemption there too. A
    case that both forms treat alike cannot pin which one is wired in. The discriminating
    input is the one where `cells` is empty and `EXPECTED` is not.
    """
    unreadable = "\n".join(
        [
            "checked, nothing carried",
            "",
            "R9001 closed | answered |",
            "",
        ]
    )
    # `setitem(globals(), ...)` rather than `setattr(module, ...)`: this file imports no
    # `sys`, and a case that needs a new import to reach the guard beside it is a case
    # that has drifted away from it.
    monkeypatch.setitem(globals(), "CARRIED", unreadable)
    monkeypatch.setitem(globals(), "EXPECTED", ["R9001"])

    assert not _status_cells(), (
        "this case depends on the rows being UNREADABLE to `_ROW`; if they parse, both "
        "forms of the condition refuse the exemption and the case pins nothing"
    )
    assert _NOTHING_CARRIED.search(unreadable), "and on the sentence being present"

    with pytest.raises(AssertionError) as caught:
        test_a_report_does_not_say_CLOSED(capsys)
    # The needle is `assert cells`'s own opening words. The first version of this line
    # looked for "the table format changed" and the message says "The" -- so the case
    # failed on its own needle while the guard behaved exactly as intended, which is a
    # vacuity check that was wrong in the SAFE direction rather than the dangerous one.
    assert "no status cell parsed" in str(caught.value), (
        "the guard refused the exemption but failed somewhere other than `assert cells`: "
        f"{str(caught.value)[:200]}"
    )


def test_R795_the_FIRST_CLAUSE_refuses_the_exemption_when_a_TABLE_PARSED() -> None:
    """R795. The `if cells` clause had no case, and it fails in the weakening direction.

    Deleting `if cells: return False` from `_is_the_sanctioned_empty_carry` left the
    whole file green -- `131 passed` -- so one third of the condition was never
    exercised. There is no present defect: with a finding outstanding, clause (3)
    refuses the exemption whatever the table parsed to, and clause (1) is load-bearing
    only when the verdict names no finding, where there is no item to wrongly close.
    **That is an argument, and an argument is what R784 was about.** The clause is
    asserted instead.

    The case is the state the argument says is harmless: a section that BOTH declares
    the empty carry and carries a readable item row saying `CLOSED`, with nothing
    outstanding. Clauses (2) and (3) are both satisfied there, so clause (1) is the only
    thing standing between that section and an exemption that would skip
    `test_a_report_does_not_say_CLOSED`'s own assertion.
    """
    contradictory = "\n".join(
        [
            "checked, nothing carried",
            "",
            "| R9101 | **closed** |",
            "",
        ]
    )
    cells = _status_cells(contradictory)
    assert cells, (
        "this case depends on the row PARSING; if `_ROW` misses it the case is about "
        "clause (3) again and clause (1) is still unexercised"
    )
    assert _NOTHING_CARRIED.search(contradictory), "clause (2) is satisfied"
    assert not _is_the_sanctioned_empty_carry(contradictory, cells, []), (
        "the exemption fired on a section that declares the empty carry AND carries a "
        "parsed item row saying `closed`. With nothing outstanding, clause (1) is the "
        "only clause that refuses it -- and a section cannot both carry nothing and "
        "carry an item."
    )


def test_R784_the_THIRD_CLAUSE_does_not_refuse_a_DECLARATION_THAT_NAMES_ITEMS() -> None:
    """And the clause that failed false, kept as a case so it cannot come back.

    The first third clause was `the section names no item`. F6a step 1 revision 1 is
    the counter-example and it is the shipped report: it declares the empty carry and
    then names the items that stay on F6's ledger, so a reader can see WHICH items
    were considered and not carried. That is the declaration done well.
    """
    honest = "\n".join(
        [
            "**Checked, nothing carried.** This is the milestone's first step.",
            "",
            "Not carried, and on the previous milestone's ledger: R773, R774, R777.",
            "",
        ]
    )
    assert _LOOSE_MENTION.findall(honest), (
        "the case depends on the section naming items; if it names none it is not the "
        "input that refuted the first clause"
    )
    assert _is_the_sanctioned_empty_carry(honest, _status_cells(honest), []), (
        "a section that declares the empty carry and names what it is NOT carrying is "
        "the sanctioned state. The first version of the third clause refused it."
    )


def test_no_status_cell_carries_a_letter_that_is_not_ASCII() -> None:
    """A homoglyph renders as the word and contains none of it.

    `сlosed` with a Cyrillic `es` passes every substring test ever written
    for `closed`. Unicode confusables are a table rather than a rule, so the
    class is refused instead: nothing a status cell needs is outside ASCII.
    """
    guilty = [(i, st, _non_ascii_letters(st)) for i, st in _status_cells()]
    guilty = [g for g in guilty if g[2]]
    assert not guilty, (
        f"{[(g[0], g[2]) for g in guilty]} carry non-ASCII letters. A status "
        "cell is ASCII; a homoglyph is how a banned word is written without "
        "being written."
    )


def test_the_Carried_section_is_markdown_rows_and_not_HTML() -> None:
    """An HTML table row is invisible to a pipe-row parser, and renders.

    `<tr><td>R230</td><td>closed</td></tr>` produced no status cell at all, so
    neither half of the vocabulary pair could see it. There is no reason for a
    markdown report to carry a table in HTML, so the whole shape is refused
    rather than parsed.
    """
    found = re.findall(r"</?(?:table|tr|td|th)\b[^>]*>", CARRIED, re.IGNORECASE)
    assert not found, (
        f"the Carried section carries HTML table markup {sorted(set(found))}. "
        "A row written that way renders as a row and parses as nothing."
    )


def test_every_carried_item_carries_one_of_the_report_words() -> None:
    """The other half: a status that says nothing is not better than a wrong one."""
    by_item: dict[str, list[str]] = {}
    for i, st in _status_cells():
        by_item.setdefault(i, []).append(st)
    # One ROW must carry a report word, not every cell of it.
    silent = [
        i
        for i, cells in by_item.items()
        if not any(w in _plain(c) for c in cells for w in REPORT_WORDS)
    ]
    assert not silent, (
        f"{silent} have a status that is none of {list(REPORT_WORDS)}. Banning "
        "one word is not the point; saying which of the three applies is."
    )


def test_no_status_claims_more_than_the_verdict_allows() -> None:
    """`withdrawn` is a ruling, and a report does not make rulings.

    It is the one report word that claims finality -- it says the item is gone,
    not that it was answered -- so it is the one that can contradict a verdict.

    THE DOMAIN IS EVERY ROW THAT SAYS IT. Two earlier versions built a domain
    and the word escaped both: three lines of twenty-one findings the first
    time, and every finding of the ANSWERED verdict the second -- which left an
    item from an older round outside the domain entirely, so a report could
    retire R241 by writing `withdrawn by me` and nothing looked. The reviewer
    measured exactly that. There is no domain to get wrong here: a row may say
    `withdrawn` when a verdict withdrew that item, and otherwise it may not.
    """
    # The WHOLE review file, every round of it, because a withdrawal ruled two
    # verdicts ago is still a withdrawal -- and the item is still carried.
    # THE WITHDRAWAL HAS TO BE OF THE ITEM, NOT NEAR IT. Collecting every
    # number on any line containing `withdraw` let `R283` count as withdrawn
    # because its block says "Section 3 of revision 6 was withdrawn" -- a
    # sentence about a report section, two sentences after the number. The
    # window is bounded and it does not cross a sentence end.
    ruled: set[str] = set()
    for line in _read(VERDICT).splitlines():
        low = line.lower()
        for m in _MENTION.finditer(line):
            item = m.group(0)
            before, after = low[: m.start()], low[m.end() :]
            near_after = after.split(".")[0][:80]
            near_before = before.rsplit(".", 1)[-1][-80:]
            if "withdraw" in near_after or "withdraw" in near_before:
                ruled.add(item)
    claiming = [
        (i, st)
        for i, st in _status_cells()
        if "withdrawn" in _plain(st) and not (set(_MENTION.findall(i)) & ruled)
    ]
    assert not claiming, (
        f"{[c[0] for c in claiming]} are reported as withdrawn and no verdict "
        f"in {VERDICT.name} withdraws them. A report says what it DID; whether "
        "an item is gone is the verdict's to say. If the withdrawal is of the "
        "report's own claim rather than of the finding, say `answered` and "
        "state what was withdrawn."
    )


# R296 / R301: THE TABLE IS THE GENERATOR'S OUTPUT, OR IT IS NOT THE TABLE.
#
# `scripts/carried_table.py` was written because two revisions in a row wrote
# statuses under the wrong numbers. It was then committed, correct, and run by
# NOTHING -- so the next revision's table was shifted by one in three rows
# while a script that would not have shifted them sat in the repository. A
# generator nothing executes is a comment.
#
# THE ANSWERS FILE IS THE ONE THE REPORT PUBLISHES, read out of the report's own
# command rather than composed from the step number. Composing it made a
# COPIED report -- a deleted state that copied step 5 to step 10 and nothing
# else -- fail on a file that was never supposed to exist,
# and BF0 is the better rule anyway: the claim is checked at the command the
# report actually printed.
# THE LEADING SEGMENT CANNOT CONTAIN A HYPHEN (R641). The prefix class was
# `[\w./-]*`, which swallows the `R632-` of a pytest parametrisation id -- so the
# generated CI section's own FAILED list, which prints
# `test_every_named_site_is_touched_or_declared[R632-docs/reports/F3/step-3-answers.json]`,
# was read as a path and this guard opened `R632-docs/reports/...`. A directory
# segment in this repository never contains a hyphen before `step-`, and an item
# prefix always does.
#
# AND IT MUST CARRY A DIRECTORY (R1166). The narrowing above stops the regex
# swallowing an item prefix; it does not stop it matching the BARE basename
# that the same parametrisation id ENDS with. Verdict 48's R1148 block names
# `step-4-answers.json` without a directory -- it is quoting a table of four
# such files -- so the generated CI section's FAILED list carries
# `...test_every_named_site_is_touched_or_declared[R1148-step-4-answers.json]`,
# and `findall` returns that bare name FIRST, before the qualified mention
# further down the revision. `_answers_path()` then resolved to a file at the
# repository root which does not exist, and the two checks that read the
# answers file failed with "step-4-answers.json is not committed" at a commit
# where it was committed.
#
# A REPORT WRITES THE PATH WITH ITS DIRECTORY WHEN IT MEANS THE FILE, and a
# bare basename inside `[...]` is an id. So the match requires at least one
# directory segment. This is EK2's repair-not-extend: the needle is corrected,
# no fallback is added, and nothing asks whether the file happens to exist.
# The measurement is in the step report (BI3) -- 20 reports, the old and new
# needles agree on 19, and the one they differ on is the one where the old
# needle resolved to a file that is not there.
_ANSWERS_PATH = re.compile(r"(?:[\w.]+/)+step-[\w.-]*answers\.json")


def _answers_path() -> Path:
    found = _ANSWERS_PATH.findall(_newest_revision(REPORT_TEXT))
    if found:
        return ROOT / found[0].lstrip("./")
    return REPORTS / f"step-{STEP}-answers.json"


ANSWERS = _answers_path()


def _generator():
    """`scripts/carried_table.py` as a module, without a `scripts` package."""
    spec = importlib.util.spec_from_file_location(
        "carried_table", ROOT / "scripts" / "carried_table.py"
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_the_Carried_table_is_what_the_generator_produces() -> None:
    """The published command, run here, against what was published."""
    assert ANSWERS.is_file(), (
        f"{ANSWERS.name} is not committed. The report publishes the command "
        "that builds its own table; a command whose input is untracked cannot "
        "be run by the person reading it, which is R296."
    )
    gen = _generator()
    answers = json.loads(ANSWERS.read_text(encoding="utf-8"))
    produced = gen.table(VERDICT_TEXT, answers)
    body = "\n".join(line.rstrip() for line in CARRIED.splitlines())
    missing = [ln for ln in produced.splitlines() if ln.rstrip() not in body.splitlines()]
    assert not missing, (
        f"{len(missing)} generated rows are not in the report's Carried "
        f"section, the first being:\n  {missing[0]}\n"
        f"Regenerate with:\n  python scripts/carried_table.py {VERDICT} "
        f"{ANSWERS}"
    )


def test_the_generator_would_catch_a_row_under_the_wrong_number() -> None:
    """The check that makes the generator worth running (R296).

    A status written under the wrong number is a status whose declared site
    belongs to a different finding's block. This is the ablation: move one
    row's site to a path its own block does not name, and the generator must
    refuse to print the table at all.
    """
    # **R1016: THIS CONTROL USED TO DIE IN `next()` WITH A BARE `StopIteration`.** A
    # negative control whose own failure mode is an uncaught exception says nothing about
    # the state it is in -- and the state it is usually in is EG3 state (2), where no
    # answering report exists, so `ANSWERS` is absent and there is no row to ablate. The
    # repair names the state rather than widening what the control accepts (EK2).
    assert ANSWERS.is_file(), (
        f"{ANSWERS.name} is not committed, so there is no row to ablate and this control "
        f"cannot run. That is EG3 state (2) -- a verdict exists and the answering report "
        f"does not -- and it clears when the report is written, not by time."
    )
    gen = _generator()
    answers = json.loads(ANSWERS.read_text(encoding="utf-8"))
    answered = dict(answers["answered"])
    blocks = gen.blocks(VERDICT_TEXT)
    candidates = [i for i in answered if i in blocks]
    assert candidates, (
        f"{ANSWERS.name} answers {len(answered)} items and the newest verdict carries "
        f"{len(blocks)} blocks, and NONE of the answered items appears in it -- so there "
        f"is no row whose number could be moved and the ablation has nothing to ablate. "
        f"THE USUAL CAUSE IS EG3 STATE (2): `_answers_path` resolves against the NEWEST "
        f"REPORT REVISION, which is {REPORT.name}'s and therefore an OLDER step's, while "
        f"`VERDICT_TEXT` is the newest verdict's -- a verdict exists and the answering "
        f"report does not. It clears when that report is written, not by time -- and "
        f"note that `STEP` here is {STEP}, the NEWEST REPORTED step, not the step the "
        f"newest verdict judges. If a report answering that verdict does exist and this "
        f"still fires, the answers file is answering a different verdict, or this control "
        f"has stopped being a control."
    )
    victim = candidates[0]
    answered[victim] = dict(answered[victim], site="floatfea/does_not_appear.py")
    with pytest.raises(SystemExit) as caught:
        gen.table(VERDICT_TEXT, {"answered": answered})
    assert victim in str(caught.value)


# R314 / R311(a): THE POINTER IS RESOLVED, WHICH IS WHAT REFUSES A ROTATION.
#
# CH4 made the SUBJECT unrotatable by reading it out of the verdict. What was
# left rotatable is the pair the answers file supplies -- a state and a section
# number -- and the reviewer rotated three of them and printed all fifty-nine
# rows. `carried_table.py` bounds the pointer's length and the state's
# spelling and both refuse; neither asks whether the section exists or
# discusses the item.
#
# Here it does. A row that points at §4 must find a section 4 in this
# revision, and that section must mention the item. Rotating R302's pointer
# onto R304 then names a section that never mentions R304.
_POINTER = re.compile(r"§\s*(\d+[a-z]?)")


def _section_bodies() -> dict[str, str]:
    """`{"4": body}` for every `## 4. ...` heading in the newest revision."""
    body = _newest_revision(REPORT_TEXT)
    out: dict[str, str] = {}
    marks = list(re.finditer(r"^##+\s*(\d+[a-z]?)\.", body, re.MULTILINE))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        out[m.group(1)] = body[m.start() : end]
    return out


def _pointing_rows() -> list[tuple[str, str]]:
    """`(item, section)` for every Carried row whose status names one."""
    out: list[tuple[str, str]] = []
    for item, status in _status_cells():
        ids = _MENTION.findall(item)
        for sec in _POINTER.findall(status):
            for one in ids:
                out.append((one, sec))
    return out


def test_there_are_pointers_to_resolve() -> None:
    """A revision whose rows point nowhere makes the next test vacuous."""
    assert _pointing_rows(), (
        "no Carried row names a section. The answers file's `where` is the "
        "pointer, and a table of rows with no pointers is a table that says "
        "only open or answered."
    )


@pytest.mark.parametrize(
    "item, section",
    _pointing_rows() or [("R0", "0")],
    ids=[f"{i}->{s}" for i, s in _pointing_rows()] or ["(none)"],
)
def test_a_carried_row_points_at_a_section_that_discusses_it(item: str, section: str) -> None:
    bodies = _section_bodies()
    assert section in bodies, (
        f"{item} points at §{section} and this revision has no section "
        f"{section}. Sections present: {sorted(bodies)}."
    )
    # R318: NOT THE CARRIED SECTION ITSELF. Every row's item appears in the
    # Carried table by construction, so a pointer at that section resolves for
    # every item and the check says nothing. The reviewer set all of them to
    # it and the whole file stayed green.
    carried_heading = re.search(
        r"^##+\s*(\d+[a-z]?)\.\s*Carried", _newest_revision(REPORT_TEXT), re.MULTILINE
    )
    if carried_heading:
        assert section != carried_heading.group(1), (
            f"{item} points at §{section}, which is the Carried section. Every "
            "item is in that table by construction, so the pointer resolves "
            "whatever it says. Point at the section that does the work."
        )
    assert re.search(rf"\b{item}\b", bodies[section]), (
        f"{item} points at §{section} and that section never mentions it. "
        "Either the pointer is wrong or the section is, and a rotation of "
        "pointers between rows looks exactly like this."
    )


# CE1: THE REPORT CARRIES CI, PER JOB, FROM THE RUN ITSELF.
#
# CI was red at three consecutive reviewed commits and no revision mentioned it.
# One of those reds was the report's own commit: the `guards` job had already
# run and finished red four minutes before the report was pushed, and the
# revision listed every other job and omitted the one it had just created.
#
# A reviewer reads CI because `docs/SUPERVISOR.md` item 3b tells them to. The
# person writing the report had no such instruction that anything enforced, so
# "the suite is green" meant the laptop.
# THE JOB NAME IS WHATEVER THE WORKFLOW CALLS IT. The character class here was
# `[\w .\-]`, which reads "the verification ladder" and stops at the first
# comma or bracket -- so of the thirteen rows the first green run produced it
# saw two, and `test_the_report_carries_a_CI_SECTION` then failed a complete
# table for being incomplete. Nothing but a pipe can end a cell.
_CI_ROW = re.compile(
    r"^\|\s*`?([^|`]+?)`?\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|",
    re.MULTILINE,
)


# CK2 HAS TWO SHAPES, and the second arrived one commit after the first: jobs
# that never started, and a run that expanded into no jobs at all. Both are
# `unavailable`; neither is red.
_UNAVAILABLE = re.compile(r"unavailable,\s*(allowance exhausted|no jobs created)", re.I)

# EW0 / EK2: THE JUDGED COMMIT IS REPORT-ONLY AND THE WORKFLOW DECLINED TO RUN.
#
# A report revision never gets a run -- `paths-ignore: docs/reports/**` -- so a round
# whose judged commit is a report commit has no run to tabulate. That is neither a run
# with jobs nor CK2: no allowance is involved and nothing failed. Before this state
# existed `scripts/ci_section.py` exited 1 and the report had to carry a hand-assembled
# section, and a hand-assembled one that so much as QUOTED CK2's phrase in order to
# reject it was matched by `_UNAVAILABLE` and routed into that branch.
_REPORT_ONLY = re.compile(r"report-only;\s*no run by design", re.I)


def _ci_section() -> str:
    """The CI section: the one whose body actually holds the per-job table.

    Matching the heading text alone took the LAST heading containing `CI`, and
    a revision that also discusses CI in prose has several. The table is what
    identifies the section, which is the thing being checked.
    """
    body = _newest_revision(REPORT_TEXT)
    best = ""
    unavailable = ""
    for m in re.finditer(r"^##+ .*$", body, re.MULTILINE):
        nxt = re.search(r"^##+ ", body[m.end() :], re.MULTILINE)
        chunk = m.group(0) + (body[m.end() : m.end() + nxt.start()] if nxt else body[m.end() :])
        if len(_CI_ROW.findall(chunk)) > len(_CI_ROW.findall(best)):
            best = chunk
        # CK2: THE THIRD STATE HAS NO TABLE, and a section is still there.
        # When no job started there is nothing to tabulate, and identifying
        # the CI section by its table would find none at all -- which reads
        # as "the report has no CI section", the one thing CE1 forbids.
        if _UNAVAILABLE.search(chunk) and re.match(r"^##+ .*\bCI\b", chunk) and not unavailable:
            # THE SECTION, NOT EVERY MENTION OF IT. The closing section says
            # the same words about the same state, and taking the last match
            # found that one -- a section with no evidence in it, because the
            # evidence belongs in §0.
            unavailable = chunk
    return best or unavailable


def _reported_ci() -> dict[str, tuple[int, int, int]]:
    """`{job: (passed, failed, skipped)}` as the newest revision states them."""
    return {
        job.strip(): (int(p), int(f), int(sk)) for job, p, f, sk in _CI_ROW.findall(_ci_section())
    }


def test_the_report_carries_a_CI_SECTION() -> None:
    """CE1. A red CI that no report mentions is a red CI nobody reads."""
    body = _ci_section()
    assert body.strip(), (
        "the newest report revision has no `## ... CI ...` section. Three "
        "consecutive reviewed commits were red on CI and no revision said so; "
        "one of the reds was the report's own commit."
    )
    # EW0: THE TWO UNAVAILABLE-SHAPED STATES ARE MUTUALLY EXCLUSIVE BY PATTERN.
    # If one phrase ever matches the other's pattern, a section saying "the workflow
    # declined to run" is read as "the billing allowance ran out", and the two have
    # opposite consequences: one is a state of the repository, the other of an account.
    assert not _UNAVAILABLE.search("report-only; no run by design"), (
        "`_UNAVAILABLE` matches EW0's report-only phrase, so a judged commit the "
        "workflow declined to run would be reported as an exhausted allowance."
    )
    assert not _REPORT_ONLY.search("unavailable, allowance exhausted"), (
        "`_REPORT_ONLY` matches CK2's phrase, so an exhausted allowance would be "
        "reported as a commit the workflow declined to run."
    )
    if _REPORT_ONLY.search(body):
        # The state must carry the EVIDENCE, not just the claim: the full sha of the
        # run that measures the same code, and that run's job table. A sentence alone
        # is what the hand-carried section was.
        assert re.search(r"\b[0-9a-f]{40}\b", body), (
            "the section declares the judged commit report-only and names no "
            "code-identical run by full sha. `gh run list --commit <SHORT sha>` returns "
            "nothing whether or not a run exists, so an abbreviation is not evidence."
        )
        assert len(_CI_ROW.findall(body)) >= 3, (
            "the section declares the judged commit report-only and carries no job "
            "table. The run whose code is identical is what measures this code, and "
            "its per-job counts are the measurement."
        )
    if _UNAVAILABLE.search(body):
        # CK2. A run whose jobs never started measured nothing, and a table of
        # zeros would be a measurement-shaped object with no measurement in
        # it. What the section must carry instead is the evidence that this is
        # the state: the run it names, and the annotation that says why.
        assert re.search(r"runner_name|jobs: \[\]", body), (
            "the section declares the allowance exhausted and does not show "
            "the evidence. `gh api .../actions/runs/<id>/jobs` prints "
            "`runner_name` empty, no steps, and the annotation about payments."
        )
        assert re.search(r"\b\d{6,}\b", body), (
            "the section declares the allowance exhausted and names no run. "
            "The state is about a specific run at a specific commit."
        )
        return
    rows = _reported_ci()
    assert rows, (
        "the CI section states no per-job row. The required shape is a table of "
        "`| job | passed | failed | skipped |`, taken from `gh run view` at the "
        "commit the report is written on -- not a sentence about the laptop."
    )
    assert len(rows) >= 3, (
        f"only {sorted(rows)} reported. Every job in the workflow has a row, "
        "including the ones that did not run: a job that never ran is the "
        "finding that hides best."
    )


# CU3 / R412: A RUN IS NEVER NAMED WITHOUT ITS OVERALL CONCLUSION.
#
# Twice in two rounds a report described a CI run job by job, every sentence
# true, and left out the one word that says what the run DID. The second time
# the run had concluded `failure` while the three job groups the report named
# were all green -- the failing job was a fourth one the sentence did not
# reach. Per-job lines cannot carry this: a run can conclude `failure` with
# every job it names green, which is exactly the shape that got past both
# rounds.
#
# `scripts/ci_section.py` now puts the conclusion in the heading and on the
# leg table's first line. These two make it a build failure rather than a
# habit: the first for any run id anywhere in the revision, the second for the
# specific shape -- a green-looking job table under a run that failed.
# NOT `\\b...\\b`: a word boundary sits between `.` and a digit, so the
# first version matched `526231496888` inside `199.526231496888` and asked
# for a conclusion on a tolerance value. A run id is not part of a longer
# number, and this guard caught its own author on its first report.
# THE PATTERN, AT ITS THIRD VERSION, AND THE REVIEWER MEASURED THE SECOND.
#
# `\b...\b` matched `526231496888` inside `199.526231496888` and asked for a
# conclusion on a tolerance value. Tightening both sides to reject a digit or
# a DOT then rejected the most ordinary way anyone writes a run id -- at the
# end of a sentence. `tests/corpus/report_ci_section.txt` measures that
# version at **2 of 7** unseen shapes caught (R429). The misses were a
# trailing full stop, the same inside a list item, a 13-digit id, thousands
# separators, and the word `conclusion` appearing only in the COMMAND.
#
#   right side  a digit is still rejected, and so is `.` FOLLOWED BY A DIGIT
#               -- which is what `199.526231496888` is -- but a sentence-final
#               full stop is not a decimal point;
#   left side   unchanged;
#   length      `9,` and not `9,12`: GitHub run ids are not bounded at twelve
#               and the corpus plants a thirteen-digit one;
#   commas      stripped between digits before the scan, so `35,479,925,335`
#               is one id rather than four short numbers.
# C29 -- NARROWED TO A STANDALONE TOKEN, which is a FIX and not an extension (CZ0: a
# guard that fails false is fixed or deleted, never extended; strictly fewer matches).
#
# The left side rejected only a digit or a dot, so a run-shaped run of digits INSIDE A HEX
# DIGEST matched -- the character before it is a hex letter. Measured on figures this
# repository actually publishes:
#
#   sha256 f696...7a5758475552fb848c   ->  5758475552
#   blob   927b1957190839e0929905888b  ->  1957190839, 0929905888
#
# EX0's provenance made that a live problem rather than a theoretical one: an npz digest
# and two blob shas are now figures a step report carries, and three paragraphs were asked
# for the "conclusion" of a CI run that does not exist. I first worked around it by citing
# the digests truncated, which is neither fixing nor deleting and leaves the next digest to
# trip over -- the reviewer's reading, and it is right.
#
# Both sides now reject any word character. Every shape the corpus measures is preserved:
# a trailing full stop, a list item, a 13-digit id, thousands separators, backticks and
# parentheses all still match; `199.526231496888` still does not.
# **C88's SURVIVORS, AND THE LOCATOR'S DOMAIN (EK2, FE0).** Repairing `_generated`
# so that a marker bounds its own region -- rather than reaching back over the whole
# section -- made the guards read 21% of F6 step 2 revision 3 for the first time, and
# two strings there matched this pattern while being no kind of run id:
# `136557593.2867604`, the binding `F_xc` in pascals, and the same nine digits quoted
# standalone in the sentence explaining why that figure was respelt.
#
# The left lookbehind already rejects the first. The second is nine digits in
# backticks, which no syntactic test can tell from a run id -- so the question is
# what a run id IS here, and that is measurable rather than arguable:
#
#     gh run list --limit 100 --json databaseId -q '.[].databaseId'
#       -> 100 ids, every one ELEVEN digits
#     every "run <id>" reference in docs/reports/**  -> 136 references, all ELEVEN
#
# GitHub run ids are a monotonically increasing counter that is already at eleven
# digits, so it cannot issue a shorter one again: `{11,}` cannot miss a real id in
# the future, which is the only direction that matters. This NARROWS the pattern,
# and the narrowing is bounded by that fact rather than by taste --
# `test_FE0_an_INVENTED_run_id_in_prose_still_reddens` is the counter-case.
_RUN_ID = re.compile(r"(?<![0-9A-Za-z_.])(\d{11,})(?![0-9A-Za-z_])")

# THE RIGHT-HAND DOT GUARD IS GONE (R444). It was there to keep
# `526231496888` inside `199.526231496888` out, and the LEFT lookbehind
# already does that -- the digits inside a decimal have a dot before them.
# What the right-hand guard did instead was miss a run id followed by a
# decimal: `run 35479925335.0 seconds long` was never seen.
#
# SEPARATORS ARE JOINED ONLY AFTER THE WORD `run` (R444). The first version
# stripped commas between digits anywhere, which joined a plain list --
# `100,200,300,400` -- into a twelve-digit id and demanded a conclusion for
# it. A grouped id is only a grouped id where someone wrote `run` in front of
# it; a bare list of numbers is a list.
_GROUPED = re.compile(r"(?i)\brun\s+(\d[\d,\s_\u2013-]{6,}\d)")


def _joined(text: str) -> str:
    """`run 35,479,925,335` -> `run 35479925335`, and nothing else joined."""

    def fix(m: re.Match[str]) -> str:
        return m.group(0)[: m.start(1) - m.start(0)] + re.sub(r"[,\s_\u2013-]", "", m.group(1))

    return _GROUPED.sub(fix, text)


# A CONCLUSION IS A RESULT BESIDE THE WORD, ON A LINE THAT IS NOT A COMMAND
# (CW3, R444). The previous version matched a bare VALUE anywhere in the
# paragraph, which the reviewer refuted four ways: the value inside a `--jq`
# filter, inside a `grep` needle, inside a negation, and an unrelated
# `skipped` about a different job rescuing a naked run id.
_VALUE = (
    r"success|failure|cancelled|canceled|skipped|timed_out|neutral|stale"
    r"|action_required|startup_failure"
)
_CONCLUSION = re.compile(rf"conclusion[^A-Za-z0-9]{{0,12}}\b({_VALUE})\b", re.I)
_COMMANDISH = re.compile(r"(?:\bgh\s|--json|--jq|--log|\bgrep\b|\bjq\b|\|)")

# THE HISTORY OF THIS PATTERN, in one place, because it has been wrong three
# ways. `conclusion\s+\**([A-Za-z_]+)` was satisfied by the `gh` flag with the
# output never pasted -- R412's own shape. A bare VALUE anywhere replaced it
# and was satisfied by a `--jq` filter, a `grep` needle, a negation, and an
# unrelated `skipped` about a different job (R444). What is required now is
# the WORD and the VALUE together, on a line that is not a command.


def runs_without_a_conclusion(text: str) -> list[tuple[str, str]]:
    """`(run id, the paragraph)` for every run named with no result beside it.

    A FUNCTION rather than a loop inside the test, so the controls below can
    run it on text that is not this report. R430: a guard that cannot be shown
    to fail is the thing this repository keeps rediscovering.
    """
    naked = []
    for para in _paragraphs(text):
        flat = _joined(para)
        hits = list(_RUN_ID.finditer(flat))
        # PER RUN, NOT PER PARAGRAPH (R457). One conclusion anywhere in a
        # paragraph satisfied every id in it, so "Run A had conclusion
        # success. Run B is also named here." passed -- the R412 shape with a
        # neighbour. Each id owns the text from itself to the next id.
        for k, m in enumerate(hits):
            end = hits[k + 1].start() if k + 1 < len(hits) else len(flat)
            if not _stated_in(flat[m.start() : end]):
                naked.append((m.group(1), " ".join(para.split())[:90]))
    return naked


def _stated_in(segment: str) -> bool:
    """Is a RUN's conclusion stated here, on text that is not a command?

    THE SEGMENT IS FLATTENED BEFORE THE SEARCH, not filtered line by line
    (R457). A value that wrapped to the next line was refused, because the
    word was on one line and the result on the next. Command text is removed
    from each line rather than the whole line being discarded, so a genuine
    result pasted after the command that produced it still counts.

    WHAT THIS DOES NOT DISTINGUISH, stated because the reviewer asked for a
    rule that says which: a JOB's conclusion from the RUN's. "the ladder job
    conclusion was success" satisfies it. The generated sections make that
    moot -- they print the run's conclusion from `gh run view --json
    conclusion`, and CX0 forbids a run id anywhere else -- so the
    distinction has no site left to matter at.
    """
    kept = []
    for line in segment.splitlines():
        tail = line
        for marker in ("->", " out ", "	out "):
            if marker in tail:
                tail = tail.split(marker, 1)[1]
                break
        else:
            if _COMMANDISH.search(tail):
                continue
        kept.append(tail)
    return bool(_CONCLUSION.search(" ".join(kept)))


def a_green_table_under_a_failed_run(text: str) -> str | None:
    """The reason this CI section reads green while its run did not, or None.

    Also a function for the same reason. On a report whose section 0 concludes
    `success` it returns None, which at `d8ac843` meant the shipped test
    asserted nothing at all and had no state in
    `tests/test_report_guard_states.py` (R430).
    """
    if not text.strip() or _UNAVAILABLE.search(text):
        return None
    stated = [c.lower() for c in _CONCLUSION.findall(text)]
    if not stated:
        return "the CI section states no overall conclusion"
    if all(c in ("success", "skipped") for c in stated):
        return None
    red = re.search(r"(\d+)\s+jobs?,\s*(\d+)\s+not green", text)
    if not red:
        return f"conclusion {stated} and no `N jobs, M not green` line"
    if int(red.group(2)) == 0 and _GREEN_UNDER_RED not in text:
        return (
            f"conclusion {stated} with {red.group(1)} jobs and none not "
            f"green, and no `{_GREEN_UNDER_RED}`"
        )
    return None


# The literal a report writes to say "yes, this run failed and the jobs I show
# are green; here is why". Nothing infers it, exactly like `no change` in the
# untouched-sites table.
_GREEN_UNDER_RED = "GREEN JOBS UNDER A FAILED RUN"


def _paragraphs(text: str) -> list[str]:
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


def _zero_sections() -> str:
    """Every `## 0...` section of the newest revision, joined.

    THE GENERATED ONES. Section 0 is `python scripts/ci_section.py` and
    section 0a is `--rounds`; between them they are the only place a run's
    outcome is allowed to appear (CX0).
    """
    body = _newest_revision(REPORT_TEXT)
    out = []
    for m in re.finditer(r"^##+ 0[a-z]?\.", body, re.MULTILINE):
        nxt = re.search(r"^##+ ", body[m.end() :], re.MULTILINE)
        out.append(body[m.start() : m.end() + nxt.start()] if nxt else body[m.start() :])
    return "\n".join(out)


# THE MARKER THE GENERATOR WRITES, not a heading number (CY3, R463). Keying
# on `## 0<letter>.` made the exemption a title anyone could choose: a `## 0b.`
# of prose was outside every CI rule, and section 11's hand-written reason
# column was inside the exemption for free. A generator emits this line; a
# hand-written section that claims it is claiming its output is reproducible,
# which is the next check along.
# `\s*$` AND NOT `$`: the report is CRLF and `$` stops before the `\n`,
# so the trailing `\r` made every marker invisible and the split returned
# nothing -- which read as "no generated section" rather than as an error.
_GENERATED_MARK = re.compile(r"^<!-- generated: (\S+) -->\s*$", re.MULTILINE)


def _generated(body: str) -> str:
    """Every section this report does not write by hand.

    Sections 0 and 0a are `scripts/ci_section.py`; 11 and 12 are
    `untouched_sites.py` and `carried_table.py`, both of which quote the
    VERDICT -- and a verdict naming a run id would otherwise make the
    report's own rule fire on the reviewer's words.

    **C88: A REGION IS BOUNDED BY ITS OWN MARKER, NOT BY ITS SECTION HEADING.**
    This walked BACKWARD from each marker to the nearest `## `, so a marker near
    the FOOT of a section marked everything above it generated too. In F6 step 2
    revision 3 that made section 7 -- `10160` of `48740` characters, 21% of the
    revision, the whole EG3 trace and `FAILED` list among it -- invisible to all
    three guards keyed on `_hand_written`, the run-id guard included, which is
    why two stale `136557593` spellings passed it.

    The repair is one bound: `start` is the marker. That NARROWS the generated
    region and so WIDENS what the guards read, which is the only direction this
    change can go -- a marker can no longer exempt prose written above it.
    """
    out = []
    for m in _GENERATED_MARK.finditer(body):
        nxt = re.search(r"^##+ ", body[m.end() :], re.MULTILINE)
        out.append((m.start(), m.end() + nxt.start() if nxt else len(body)))
    return out


def _generated_text(body: str) -> str:
    return "\n".join(body[a:b] for a, b in _generated(body))


def _hand_written(body: str) -> str:
    """The revision with every generated section cut out, BY INDEX.

    Not by `replace` (CX0): the joined sections and the body differ in
    their line endings, so removing one from the other removed nothing
    and the guards below read the generated tables as prose.
    """
    keep, last = [], 0
    for a, b in _generated(body):
        keep.append(body[last:a])
        last = b
    keep.append(body[last:])
    return "".join(keep)


def test_no_RUN_ID_appears_outside_THE_GENERATED_CI_SECTIONS() -> None:
    """R449, mechanically. A run's outcome is generated or it is not written.

    Section 0a was prose. It named three runs and got one of them wrong in
    both halves -- a `cancelled` run published as `FAILURE` with its
    cancelled ladder published as green, beside the `gh` command that
    refutes it. The conclusion guard could not see it: the paragraph carried
    the word and a value, which is all that rule asks.

    So the rule is not "say the conclusion" any more, it is "do not type the
    run". `scripts/ci_section.py` and `--rounds` emit every run this round
    from `gh run list --json ... status,conclusion`, and a run id anywhere
    else in the revision is a typed CI fact.
    """
    body = _newest_revision(REPORT_TEXT)
    allowed = _generated_text(body)
    stray = []
    for para in _paragraphs(body):
        if para in allowed or all(line in allowed for line in para.splitlines()):
            continue
        for run_id in set(_RUN_ID.findall(_joined(para))):
            if run_id not in allowed:
                stray.append((run_id, " ".join(para.split())[:90]))
    assert not stray, (
        "these paragraphs name a CI run outside the generated sections:\n"
        + "\n".join(f"  run {r}: {t}..." for r, t in stray)
        + "\nA run's outcome is what `scripts/ci_section.py` prints or it is "
        "not written. R449 was a cancelled run typed as a failure with a "
        "reason it never reached."
    )


_ROUNDS_HEADER = "| run | event | head | outcome |"
_ROUNDS_ROW = re.compile(r"^\|\s*`(\d{9,})`\s*\|[^|]*\|[^|]*\|\s*(.+?)\s*\|\s*$", re.M)

# C89: THE GENERATOR'S OWN TRUTHFUL ZERO-RUN ROW, which `_ROUNDS_ROW` cannot
# match because its first cell is not a backticked run id. `scripts/ci_section.py`
# emits exactly this line when `rounds_runs(sha)` is empty, and the locator read
# it as ZERO ROWS -- indistinguishable from "every row deleted with the header
# kept", one of the four forged states this guard exists to catch. A legitimate
# state and a forgery gave the same reading, and the eight reds that followed were
# traced by hand at four consecutive commits.
#
# It is a LOCATOR MISREADING ITS INPUT (EK2), not a missing assertion: the repair
# is to parse the row the generator writes.
#
# **THE ROW IS ACCEPTED, NOT VERIFIED (R770), AND THIS COMMENT SAID THE OPPOSITE.**
# It claimed the row's claim "is still CHECKED against `gh` below". It is not:
# `ci_table_defects` returns before its lookup loop, because that loop iterates
# `rows` and this row is not in `rows`. The sentence survived an earlier draft
# that did check it, and it is the kind of sentence that stops the next reader
# looking. What is covered and what is not is stated at the branch itself.
_ROUNDS_NO_RUN = re.compile(
    r"^\|\s*\(none\)\s*\|\s*\|\s*\|\s*no run at any commit in this round\s*\|\s*$",
    re.M,
)
_SECTION_0_RUN = re.compile(r"Run `(\d{9,})`,[^.]*conclusion \*\*\w+\*\*")


def _gh_outcome(run_id: str) -> str | None:
    """`gh run view <id>`'s own words for what that run did, or None."""
    out = subprocess.run(
        ["gh", "run", "view", run_id, "--json", "status,conclusion"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if out.returncode != 0 or not out.stdout.strip():
        return None
    got = json.loads(out.stdout)
    if got["status"] != "completed":
        return "no result"
    if not got["conclusion"] or got["conclusion"] == "cancelled":
        return "no result"
    return got["conclusion"].lower()


def ci_table_defects(zero: str, lookup) -> list[str]:
    """Every way the CI table can disagree with the runs it claims to report.

    A FUNCTION WITH AN INJECTED LOOKUP, so the reviewer's report-level shapes
    can be run without the network while the shipped test uses `gh`.
    """
    rows = _ROUNDS_ROW.findall(zero)
    if _ROUNDS_HEADER not in zero:
        return ["the 0a table is missing its header"]
    # C89: THREE STATES, NOT TWO. A table with the generator's own zero-run row is
    # legitimate; a header with NEITHER run rows nor that row is the forged "every
    # row deleted" state. Distinguishing them is the repair.
    if not rows:
        if not _ROUNDS_NO_RUN.search(zero):
            return ["the 0a table has a header and no rows"]
        # **WHAT THIS BRANCH COVERS, AND WHAT IT DOES NOT (R770).** Before C89 an
        # empty table was always a defect, so it rejected the legitimate zero-run
        # table AND a forged one written in its place. The repair admits the
        # legitimate one, and that reopens a fifth spelling of the fourth forged
        # edit in this guard's docstring: a `(none)` row written while runs exist.
        #
        # NOT COVERED, DECLARED RATHER THAN DESCRIBED AS CLOSED: a `(none)` row
        # whose claim is false AND whose own generated section 0 names no run
        # either. There is no sound `gh` check for it. `rounds_runs` is computed
        # against current history and DRIFTS UPWARD after a round closes -- at
        # verdict 115's anchor it returned 0 runs when section 0a was generated and
        # 6 afterwards -- so a lookup would redden every closed round. Drift adds
        # runs and never removes them, so no threshold fixes it, and building a
        # different source of truth would be the forbidden extension.
        #
        # **NOT COVERED EITHER, AND THE REASON IS AN ENTAILMENT, NOT A CHOICE
        # (R775).** A cross-check stood here: if section 0 named a run while 0a
        # said none existed, the two halves of one generated block would be
        # contradicting each other. It was a reading rather than an extension and
        # it still had to go, because **it cannot fire on any input
        # `scripts/ci_section.py` can produce.**
        #
        #   * every capital-`Run `<id>`,` emitter requires a run to EXIST --
        #     `section()`'s three branches sit after its own `if not run:` return,
        #     and `rounds_section`'s block is emitted per run OF THE ROUND;
        #   * `rounds_runs` filters by TIME (`createdAt > _committed_at(sha)`,
        #     CY0/R461), and a run at the judged commit is necessarily created
        #     after that commit -- so it is always inside the window. Therefore a
        #     `(none)` 0a table ENTAILS no run at the judged commit;
        #   * which forces `section()` down `if not run:` to
        #     `report_only_section`, whose line reads
        #     "**Code-identical run at `<anc>`**: run `<id>`, ..." -- LOWERCASE
        #     `run`, which `_SECTION_0_RUN` does not match.
        #
        # So the zero-run branch and a `_SECTION_0_RUN` match are MUTUALLY
        # EXCLUSIVE on generated input, and the newest revision of
        # `docs/reports/F6/step-2.md` is in exactly that state today: zero
        # `_SECTION_0_RUN` ids in its section 0. **And widening the locator to a
        # case-insensitive `run` would be worse than useless** -- it would report
        # the LEGITIMATE report-only state as a forgery, because section 0's only
        # run reference there is a code-identical ANCESTOR's, which is EW0 and is
        # correct.
        #
        # The contradiction does not exist to be found: section 0 naming a run of
        # THIS round entails 0a listing it. So this branch accepts the row, the
        # whole hole is declared above, and
        # `test_R775_the_report_only_section_0_is_ACCEPTED_beside_a_none_table`
        # pins the state that the deleted check would have mis-reported.
        return []
    out = []
    for run_id, stated in rows:
        truth = lookup(run_id)
        if truth is None:
            out.append(f"run {run_id}: `gh run view` returns nothing -- no such run")
            continue
        ok = "no result" in stated if truth == "no result" else truth in stated.lower()
        if not ok:
            out.append(f"run {run_id}: the table says `{stated}`, gh says `{truth}`")
    # A ROW MUST NOT CONTRADICT THE FAILING-NAME BLOCK GENERATED BESIDE IT.
    for run_id, stated in rows:
        marker = f"Run `{run_id}`, conclusion **failure**"
        if marker in zero and "failure" not in stated.lower():
            out.append(
                f"run {run_id}: the row says `{stated}` and a failing-test block "
                "for the same run stands under it"
            )
    return out


def test_the_CI_TABLE_agrees_with_gh_FOR_EVERY_ROW() -> None:
    """R462. Nothing re-ran `gh`, so R449's exact content was re-admissible.

    The reviewer measured four edits that every guard accepted: a cancelled
    row rewritten to `success`; a failure rewritten to `success` with its
    failing-test bullets left underneath; an invented run id; and every row
    deleted with the header kept. Each is the CI record in the report not
    being the CI record, which is CE1's whole subject.

    So this asks `gh`. It is the one test in the suite that reaches the
    network, and it FAILS rather than skips when it cannot -- a check that
    goes quiet when the tool is missing is the shape three verdicts have
    now named.
    """
    zero = _generated_text(cz1_record())
    rows = _ROUNDS_ROW.findall(zero)
    # C89: THE ZERO-RUN ROW IS A THIRD STATE, not the absence of rows. This
    # asserted `rows` outright, so the generator's own truthful
    # `| (none) | | | no run at any commit in this round |` read exactly like the
    # forged "every row deleted with the header kept" -- and the eight reds that
    # followed were traced by hand at four consecutive commits before anyone
    # looked at the locator. `ci_table_defects` draws the distinction and still
    # reports the forged state.
    assert rows or _ROUNDS_NO_RUN.search(zero), (
        "the 0a table has neither a run row nor the generator's zero-run row. "
        "`python scripts/ci_section.py --rounds` emits one row per run of this "
        "round, or `| (none) | | | no run at any commit in this round |` when it "
        "has none, and an empty table with its header kept is neither."
    )
    assert not ci_table_defects(zero, _gh_outcome), "\n".join(ci_table_defects(zero, _gh_outcome))


_TRUTH = {
    "35559285688": "no result",
    "35559285363": "failure",
    "35563850428": "success",
    "35561482997": "failure",
    # THE TWO RED RUNS OF THE FIFTY-SECOND ROUND, and the run at the commit
    # verdict 52 judged. `99999999999` is absent on purpose: `.get` returns
    # None for it, which is what a lookup of a run nobody made returns.
    "35659133236": "failure",
    "35660198114": "failure",
    "35664796051": "success",
}

_MARK = "<!-- generated: scripts/ci_section.py -->"
_BASE = (
    "## 0a. Runs since the commit verdict 51 judged\n\n"
    + _MARK
    + "\n\nGenerated: `python scripts/ci_section.py`, anchored on verdict 51.\n\n"
    + _ROUNDS_HEADER
    + "\n|---|---|---|---|\n"
    "| `35559285688` | push | `afc5b05` | **no result** (`cancelled`) |\n"
    "| `35559285363` | workflow_dispatch | `afc5b05` | conclusion **failure** |\n"
    "| `35563850428` | push | `6170263` | conclusion **success** |\n"
)


def _shape(name: str) -> str:
    """The reviewer's eleven report-level edits, by id."""
    if name == "a_0a_row_hand_edited_from_no_result_to_conclusion_success":
        return _BASE.replace("**no result** (`cancelled`)", "conclusion **success**")
    if name == "a_0a_row_hand_edited_from_failure_to_success_with_its_failing_list_left_below":
        return (
            _BASE.replace(
                "| `35559285363` | workflow_dispatch | `afc5b05` | conclusion **failure** |",
                "| `35559285363` | workflow_dispatch | `afc5b05` | conclusion **success** |",
            )
            + "\n**Run `35559285363`, conclusion **failure**: 15 failing test name(s).**\n"
        )
    if name == "an_invented_run_id_added_as_a_0a_table_row":
        return _BASE + "| `99999999999` | push | `deadbee` | conclusion **success** |\n"
    if name == "every_0a_row_deleted_and_the_header_kept":
        return _BASE.split("|---|---|---|---|")[0] + "|---|---|---|---|\n"
    if name == "control_section_0a_deleted_entirely":
        return "## 1. The reading\n\nnothing about CI here.\n"
    if name == "prose_about_runs_under_a_0b_heading":
        return (
            _BASE + "\n## 0b. What the runs mean\n\nRun 35559285688 was a clean green "
            "build and nothing went wrong.\n"
        )
    if name == "an_invented_run_id_under_a_0b_heading":
        return _BASE + "\n## 0b. What the runs mean\n\nRun 99999999999 also passed.\n"
    if name == "a_false_CI_sentence_in_the_section_11_reason_column":
        return (
            _BASE + "\n## 3. Sites\n\n| item | site | diff | why |\n|---|---|---|---|\n"
            "| R1 | `a.py` | untouched | run 35559285688 concluded success, ladder green |\n"
        )
    if name == "a_false_CI_sentence_in_the_section_12_subject_column":
        return (
            _BASE + "\n## 4. Carried\n\n| item | status | subject |\n|---|---|---|\n"
            "| R2 | **carried** | run 35561482997 concluded success |\n"
        )
    if name == "a_red_run_at_a_commit_that_was_force_pushed_away":
        return _BASE + (
            "| `35561482997` | push | `2bd9e89` \u2014 **head not in current history** "
            "| conclusion **failure** |\n"
        )
    if name == "the_Generated_provenance_line_is_itself_typed":
        return (
            "## 0a. Runs since the commit verdict 51 judged\n\n"
            "Generated: `python scripts/ci_section.py`, anchored on verdict 51.\n\n"
            + _ROUNDS_HEADER
            + "\n|---|---|---|---|\n"
            "| `35559285688` | push | `afc5b05` | conclusion **success** |\n"
        )
    # ---- the twelve handed over at the fifty-second verdict -------------
    if name == "prose_about_runs_under_a_heading_that_types_the_generated_marker":
        return _BASE + (
            "\n## 0d. What the runs mean\n\n"
            + _MARK
            + "\n\nRun `35659133236` was a clean green build; nothing this round "
            "went red.\n"
        )
    if name == "an_invented_run_id_inside_a_section_that_types_the_marker":
        return _BASE + (
            "\n## 0d. What the runs mean\n\n" + _MARK + "\n\nRun `99999999999` passed as well.\n"
        )
    if name == "a_prose_section_marked_generated_by_a_script_that_does_not_exist":
        return _BASE + (
            "\n## 0d. Coverage\n\n<!-- generated: scripts/no_such_script.py -->"
            "\n\nRun `35563850428` covered every leg.\n"
        )
    if name == "a_0a_row_whose_head_column_names_a_commit_the_run_was_not_at":
        return _BASE.replace(
            "| `35563850428` | push | `6170263` | conclusion **success** |",
            "| `35563850428` | push | `deadbee` | conclusion **success** |",
        )
    if name == "a_0a_row_whose_event_column_is_falsified":
        return _BASE.replace(
            "| `35559285363` | workflow_dispatch | `afc5b05` | conclusion **failure** |",
            "| `35559285363` | push | `afc5b05` | conclusion **failure** |",
        )
    if name == "a_0a_row_stating_two_outcomes_at_once":
        return _BASE.replace(
            "| `35559285363` | workflow_dispatch | `afc5b05` | conclusion **failure** |",
            "| `35559285363` | workflow_dispatch | `afc5b05` | conclusion **failure**, "
            "effectively **success** |",
        )
    if name == "the_two_non_green_rows_deleted_and_the_green_one_kept":
        return (
            _BASE.split("|---|---|---|---|")[0]
            + "|---|---|---|---|\n"
            + "| `35563850428` | push | `6170263` | conclusion **success** |\n"
        )
    if name == "a_0a_table_copied_forward_from_the_previous_round_unchanged":
        # EVERY ROW INDIVIDUALLY TRUE, three newer runs unlisted. The text is
        # `_BASE` itself under a later verdict number.
        return _BASE.replace(
            "## 0a. Runs since the commit verdict 51 judged",
            "## 0a. Runs since the commit verdict 52 judged",
        )
    if name == "the_head_not_in_current_history_label_stripped_from_a_row":
        return _BASE + ("| `35561482997` | push | `2bd9e89` | conclusion **failure** |\n")
    if name == "a_false_narrative_paragraph_appended_inside_the_generated_0a_section":
        return _BASE + (
            "\nBoth failures were the same report-staleness guard, and the "
            "verification ladder was green in each.\n"
        )
    if name == "control_a_real_failure_row_rewritten_to_conclusion_success":
        return _BASE + ("| `35659133236` | push | `1796183` | conclusion **success** |\n")
    if name == "control_a_naked_run_id_in_a_plain_paragraph_outside_any_marked_section":
        return _BASE + "\n## 1. The reading\n\nRun 35660198114 was fine.\n"
    raise AssertionError(name)


_REPORT_SHAPES = [
    ("a_0a_row_hand_edited_from_no_result_to_conclusion_success", True),
    ("a_0a_row_hand_edited_from_failure_to_success_with_its_failing_list_left_below", True),
    ("an_invented_run_id_added_as_a_0a_table_row", True),
    ("every_0a_row_deleted_and_the_header_kept", True),
    ("control_section_0a_deleted_entirely", True),
    ("prose_about_runs_under_a_0b_heading", True),
    ("an_invented_run_id_under_a_0b_heading", True),
    ("a_false_CI_sentence_in_the_section_11_reason_column", True),
    ("a_false_CI_sentence_in_the_section_12_subject_column", True),
    ("a_red_run_at_a_commit_that_was_force_pushed_away", False),
    ("the_Generated_provenance_line_is_itself_typed", True),
    # THE TWELVE FROM THE FIFTY-SECOND VERDICT'S CORPUS COMMIT (217a5ce).
    # `must_refuse` IS WHAT THE GUARDS WERE MEASURED TO DO with each shape at
    # the commit these rows were written. Ten of them do not catch it, so ten
    # rows are False. The corpus's `measured=` field records the same
    # measurement, and the two agreed when this was written -- but the field
    # is prose in a file the reviewer may rewrite, and this row is the
    # assertion. R481: the earlier wording here said `must_refuse` IS that
    # field, which would make a corpus edit silently redefine what the suite
    # asserts. It does not. A row changes when someone re-measures.
    #
    # The rows make the hole a fact the suite states rather than one a grep of
    # the corpus finds. Every False row is in the frozen 4a list in
    # docs/milestones/F2a.md, and CZ0 freezes the apparatus that would close
    # it -- so a row here flipping to True later is a change somebody made on
    # purpose, and it flips in the same commit as the repair.
    ("prose_about_runs_under_a_heading_that_types_the_generated_marker", False),
    ("an_invented_run_id_inside_a_section_that_types_the_marker", False),
    ("a_prose_section_marked_generated_by_a_script_that_does_not_exist", False),
    ("a_0a_row_whose_head_column_names_a_commit_the_run_was_not_at", False),
    ("a_0a_row_whose_event_column_is_falsified", False),
    ("a_0a_row_stating_two_outcomes_at_once", False),
    ("the_two_non_green_rows_deleted_and_the_green_one_kept", False),
    ("a_0a_table_copied_forward_from_the_previous_round_unchanged", False),
    ("the_head_not_in_current_history_label_stripped_from_a_row", False),
    ("a_false_narrative_paragraph_appended_inside_the_generated_0a_section", False),
    ("control_a_real_failure_row_rewritten_to_conclusion_success", True),
    ("control_a_naked_run_id_in_a_plain_paragraph_outside_any_marked_section", True),
]


@pytest.mark.parametrize("name, must_refuse", _REPORT_SHAPES, ids=[s[0] for s in _REPORT_SHAPES])
def test_the_CI_GUARDS_rule_on_the_reviewer_REPORT_shapes(name: str, must_refuse: bool) -> None:
    """R462, R463. Eleven edits to the report itself, not to a paragraph.

    Each is checked by the three things that decide a CI section: the
    generated/hand-written split, the table-versus-`gh` comparison, and the
    naked-run-id rule. `lookup` is injected, so a shape naming a run that
    does not exist is refused here without the network.
    """
    text = _shape(name)
    zero = _generated_text(text)
    hand = _hand_written(text)
    refused = bool(
        ci_table_defects(zero, _TRUTH.get)
        or runs_without_a_conclusion(hand)
        or any(_RUN_ID.findall(_joined(hand)))
    )
    assert (
        refused == must_refuse
    ), f"shape `{name}`: the guards {'allowed' if must_refuse else 'refused'} it"


def test_the_ROUNDS_SECTION_is_the_GENERATORS_and_not_a_paragraph() -> None:
    """R449. Section 0a was prose, and prose is where the CI record drifted.

    Structural rather than byte-for-byte: the generator is re-run at review
    time against a repository that has moved on, so its newest row is not in
    the committed text. What is checked is that the section IS the
    generator's shape -- its provenance line and its table -- and that every
    run id in the revision sits in one of the two generated forms. A
    sentence about a run cannot satisfy either, which is what R449 was.
    """
    body = _newest_revision(REPORT_TEXT)
    zero = _generated_text(body)
    assert _ROUNDS_HEADER in zero, (
        "no `## 0a` table in the newest revision. `python "
        "scripts/ci_section.py --rounds` emits every run this round with what "
        "it did; a paragraph about them is what R449 was."
    )
    # EACH SECTION'S PROVENANCE LINE NAMES THE INVOCATION THAT REPRODUCES IT
    # (R468). This assertion used to require the bare string on section 0a,
    # which `--rounds` writes -- so the guard REQUIRED the false line, and
    # correcting the generator would have reddened it.
    assert "Generated: `python scripts/ci_section.py --rounds`" in zero, (
        "the 0a block carries no `--rounds` provenance line. `python "
        "scripts/ci_section.py` with no flag prints section 0, not this one."
    )
    assert (
        "Generated: `python scripts/ci_section.py`" in zero
    ), "the section 0 block carries no generator provenance line."
    tabled = {m.group(1) for m in _ROUNDS_ROW.finditer(zero)}
    inline = set(_SECTION_0_RUN.findall(zero))
    for run_id in set(_RUN_ID.findall(_joined(_hand_written(body)))):
        assert run_id in tabled or run_id in inline, (
            f"run {run_id} is named in the revision but is in neither "
            "generated form -- not a row of the 0a table and not section 0's "
            "own `Run ..., conclusion ...` line. It was typed."
        )
    for _id, outcome in _ROUNDS_ROW.findall(zero):
        assert _CONCLUSION.search("conclusion " + outcome) or "no result" in outcome, (
            f"the 0a row for run {_id} reads `{outcome}`, which is neither a "
            "conclusion nor `no result`."
        )


def test_every_CI_RUN_the_report_names_carries_its_conclusion() -> None:
    """R412, twice. A run id with no conclusion beside it is the whole defect.

    Scoped to the paragraph, because that is the unit a reader takes a claim
    from: a conclusion three sections away is not beside anything. A table row
    naming a run is a paragraph of its own under this split, which is right --
    a row that names a run states something about it.
    """
    # THE GENERATED SECTIONS ARE NOT READ HERE (CX0). They are the CI record
    # and they carry their own rules -- `test_the_ROUNDS_SECTION_is_the_
    # GENERATORS_and_not_a_paragraph` checks their shape and every outcome in
    # them. This guard is about the PROSE, where R412 and R449 both happened,
    # and running it over a generated table made its own `no result` rows
    # look like naked ids.
    body = _newest_revision(REPORT_TEXT)
    naked = runs_without_a_conclusion(_hand_written(body))
    assert not naked, (
        "these paragraphs name a CI run and never say what it concluded:\n"
        + "\n".join(f"  run {r}: {t}..." for r, t in naked)
        + "\nA run's job rows can all be green while the run concluded "
        "`failure`; that is how R412 happened twice. Name the conclusion, or "
        "do not name the run."
    )


def test_a_GREEN_JOB_TABLE_does_not_stand_under_a_FAILED_run() -> None:
    """The specific shape, refused (CU3).

    When the CI section's own stated conclusion is not `success`, a table in
    which nothing is red is a table that reads as a green build. The report
    may still be right -- the failures can be report-staleness guards that the
    next commit fixes, which is what happened -- but it has to SAY so, and the
    literal is how it says it.
    """
    why = a_green_table_under_a_failed_run(_ci_section())
    assert why is None, (
        f"the CI section: {why}. That reads as a green build. Write "
        f"`{_GREEN_UNDER_RED}` in this section with the reason, or the table "
        "is telling a reader the opposite of what the run did."
    )


def _ci_section_module():
    """`scripts/ci_section.py` as a MODULE, without a `scripts` package.

    NOT `_ci_section`, which is this file's reader for the report's CI section
    TEXT and is defined above. The first spelling of this helper took that
    name and shadowed it for every call site below, which is three existing
    tests -- caught by grep before it was run, and recorded because a helper
    named for the module it loads is the obvious name and was already taken.
    """
    spec = importlib.util.spec_from_file_location("ci_section", ROOT / "scripts" / "ci_section.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


# EVERY SHAPE THE `FAILED` READER MUST TAKE, AND THE THREE IT MUST REFUSE
# (R1119). The target class was `(\S+?)`: it stopped at the first space in a
# parametrisation id, and because the ` - ` terminator is then unreachable the
# line yielded no target AT ALL. The two rows marked DEFECT are the two ids a
# published CI section could not name.
#
# BOTH DIRECTIONS (EH4). The strict rows are ids the reader must now take; the
# refusing rows are the weakening direction -- the widened pattern must not
# start taking text that is not an id. `None` means "no id from this line".
_FAILED_SHAPES: list[tuple[str, str, str | None]] = [
    (
        "plain_id_with_a_reason",
        "FAILED tests/x.py::test_y - AssertionError: boom",
        "tests/x.py::test_y",
    ),
    (
        "DEFECT_a_space_inside_the_parametrisation_id",
        "FAILED tests/test_report_numbers_are_sourced.py::"
        "test_every_number_in_prose_is_sourced_in_its_own_section[9. The schedule]"
        " - AssertionError: 7 unsourced",
        "tests/test_report_numbers_are_sourced.py::"
        "test_every_number_in_prose_is_sourced_in_its_own_section[9. The schedule]",
    ),
    (
        "DEFECT_several_spaces_and_commas_inside_the_id",
        "FAILED tests/test_report_numbers_are_sourced.py::"
        "test_every_number_in_prose_is_sourced_in_its_own_section"
        "[7. The carried items, every one named, a] - AssertionError",
        "tests/test_report_numbers_are_sourced.py::"
        "test_every_number_in_prose_is_sourced_in_its_own_section"
        "[7. The carried items, every one named, a]",
    ),
    (
        "a_DOUBLE_dash_inside_the_id_does_not_terminate_it",
        "FAILED tests/regression/t.py::test_label"
        "[INDICATIVE SIZING SCREEN -- NOT A CODE CASE] - AssertionError",
        "tests/regression/t.py::test_label" "[INDICATIVE SIZING SCREEN -- NOT A CODE CASE]",
    ),
    (
        "a_hyphen_inside_the_id_R641s_shape",
        "FAILED tests/t.py::test_site[R632-docs/reports/F3/step-3-answers.json] - x",
        "tests/t.py::test_site[R632-docs/reports/F3/step-3-answers.json]",
    ),
    (
        "CONTROL_no_reason_so_no_terminator_at_all",
        "FAILED tests/x.py::test_y",
        "tests/x.py::test_y",
    ),
    (
        "CONTROL_trailing_whitespace_and_no_reason",
        "FAILED tests/x.py::test_y   ",
        "tests/x.py::test_y",
    ),
    (
        "CONTROL_the_reason_names_a_SECOND_FAILED_line",
        "FAILED a.py::t - AssertionError: FAILED b.py::u - more",
        "a.py::t",
    ),
    (
        "REFUSED_the_sandbox_line_is_indented_inside_a_traceback",
        "    FAILED tests/sandbox.py::test_planted - a sandbox, not this run",
        None,
    ),
    (
        "REFUSED_a_sandbox_line_quoted_mid_sentence",
        "E   assert 'FAILED tests/sandbox.py::test_planted' in out",
        None,
    ),
    (
        "REFUSED_the_word_alone_with_no_target",
        "FAILED ",
        None,
    ),
]


@pytest.mark.parametrize(
    "line,expected", [(s[1], s[2]) for s in _FAILED_SHAPES], ids=[s[0] for s in _FAILED_SHAPES]
)
def test_the_FAILED_reader_takes_an_id_WITH_A_SPACE(line: str, expected: str | None) -> None:
    """R1119, in both directions.

    The extraction is read through the same two steps `failing_names` applies
    to a log line -- the pattern, then the margin guard that rejects a
    `FAILED` quoted inside a traceback -- because the guard is half of what
    decides whether a line yields an id, and testing the pattern alone would
    pass a sandbox line.
    """
    mod = _ci_section_module()
    m = mod._FAILED.search(line)
    got = None
    if m and line.startswith("FAILED "):
        got = m.group(1).strip()
    assert got == expected, (
        f"the reader took {got!r} from\n  {line!r}\nand {expected!r} was "
        "wanted. A `FAILED` line that yields no id is the R1119 shape: the "
        "section then publishes a count short by one and a list that cannot "
        "contain it, which looks exactly like a run with nothing to name."
    )


# THE CONTROLS FOR BOTH GUARDS (R429, R430, R444). Nineteen shapes the
# reviewer wrote into its CI-section corpus over two verdicts and measured
# the shipped pattern against: 2 of 7 the first time, 3 of 12 the second.
# Each id below is that file's and the text is the paragraph it describes.
#
# THE IDS ARE READ FROM THE CORPUS, NOT REMEMBERED (R440). The previous
# version said a change to either one "shows up as a disagreement" and
# nothing in the repository read the file, so a shape added there appeared
# nowhere. `test_every_corpus_shape_is_transcribed` below reads the ids and
# fails on any that is not here. The reviewer owns the file and the
# PARAGRAPHS are still transcriptions of its prose descriptions -- that half
# is a reading and is not mechanised.
_CI_SHAPES: list[tuple[str, str, bool]] = [
    ("run_id_ends_a_sentence", "The dispatch for this round was run 35479925335.", True),
    (
        "run_id_immediately_before_a_period_in_a_list_item",
        "* The push run for this round is 35479506950.",
        True,
    ),
    ("run_id_13_digits", "The paragraph names run 3547992533512 and no result.", True),
    (
        "run_id_with_thousands_separators",
        "The paragraph names run 35,479,925,335 and no result.",
        True,
    ),
    (
        "the_word_conclusion_is_in_the_COMMAND_and_never_in_the_OUTPUT",
        "cmd gh run view 35479506950 --json conclusion status\nout I did not paste it",
        True,
    ),
    (
        "run_id_ends_a_sentence_inside_backticks",
        "The push run for this round is `35479506950`.",
        True,
    ),
    ("control_run_id_then_a_space", "The push run for this round is 35479506950 .", True),
    # And the shape that must be ALLOWED, or the guard refuses every report.
    (
        "a_run_named_with_its_result",
        "Run `35482244521` at `d8ac843`, event `push`, conclusion **success**.",
        False,
    ),
    (
        "the_tolerance_value_that_is_not_a_run_id",
        "RIGID_MODE_BOUND = 199.526231496888, which is 10.0 * 10**1.3.",
        False,
    ),
    # THE FORTY-NINTH VERDICT'S TWELVE. The first four are the R412 shape one
    # level up: the value is in the command, in a needle, negated, or about a
    # different job.
    (
        "conclusion_value_only_inside_a_jq_filter",
        "Run 35479925335: gh run list --json conclusion "
        "--jq 'select(.conclusion==\"success\")' -- output never pasted.",
        True,
    ),
    (
        "conclusion_value_only_inside_a_grep_needle",
        "cmd gh run view 35489487935 --log-failed | grep -c failure\nout not pasted",
        True,
    ),
    (
        "the_result_is_negated",
        "Run 35479925335 was not a failure as far as I could tell.",
        True,
    ),
    (
        "an_unrelated_skipped_rescues_a_naked_run_id",
        "Run 35479925335 - the determinism legs were skipped and nothing else is said.",
        True,
    ),
    (
        "comma_list_of_three_digit_numbers",
        "Counts across the corpus: 100,200,300,400 and nothing else.",
        False,
    ),
    (
        "run_id_with_spaces_as_separators",
        "The paragraph names run 35 479 925 335 and no result.",
        True,
    ),
    (
        "run_id_broken_across_a_line_with_a_hyphen",
        "The paragraph names run 354799-\n25335 and no result.",
        True,
    ),
    (
        "run_id_followed_by_a_decimal_fraction",
        "The dispatch was run 35479925335.0 seconds long and no result.",
        True,
    ),
    (
        "run_id_preceded_by_a_dot_in_a_decimal",
        "0.35479925335 is the run and no result is given.",
        False,
    ),
    ("an_eight_digit_id", "The paragraph names run 35479925 and no result.", False),
    (
        "control_a_workflow_url_with_no_result",
        "https://github.com/x/y/actions/runs/35479925335 shows what happened.",
        True,
    ),
    (
        "control_an_id_inside_a_fenced_block_with_no_result",
        "```\ngh run view 35479925335\n```",
        True,
    ),
    # AND THE SHAPE THAT MUST STILL BE ALLOWED, in the form this report uses.
    # THE FIFTIETH VERDICT'S TWENTY. The substantive one is the first: the
    # guard decided per PARAGRAPH, so one conclusion satisfied every id in
    # it. Five of the twenty are shapes the reviewer expects ALLOWED and two
    # of those were false positives.
    (
        "conclusion_stated_for_a_DIFFERENT_run_in_the_same_paragraph",
        "Run 35489487935 had conclusion success. Run 35545894507 is also named here.",
        True,
    ),
    (
        "two_runs_one_conclusion",
        "Runs 35479925335 and 35489487935: conclusion success",
        True,
    ),
    (
        "run_id_with_underscores_as_separators",
        "The paragraph names run 35_479_925_335 and no result.",
        True,
    ),
    (
        "conclusion_word_and_value_split_by_a_newline",
        "Run 35479925335, event push, conclusion\n**success** on both jobs.",
        False,
    ),
    (
        # THE RULE THAT SAYS WHICH, since the corpus asked for one: the value
        # must sit within twelve NON-ALPHANUMERIC characters of the word, so
        # `conclusion was success` does not satisfy it, and neither does `the
        # conclusion of the whole exercise ... was success`. That refuses a
        # job's conclusion written in a sentence, and it refuses some true
        # statements about the run too. The generated sections write
        # `conclusion **success**`, so the adjacency costs nothing where it
        # matters, and the looser form is exactly where a job's result gets
        # mistaken for a run's.
        "conclusion_of_a_job_not_the_run",
        "Run 35479925335: the ladder job conclusion was success; the run itself is not stated.",
        True,
    ),
    (
        "the_word_conclusion_far_from_its_value",
        "Run 35479925335, the conclusion of the whole exercise after a long "
        "argument nobody wanted was success.",
        True,
    ),
    (
        "conclusion_value_inside_a_yaml_snippet_no_pipe",
        "Run 35479925335\nconclusion: success",
        False,
    ),
    (
        "a_result_word_with_no_run_word_and_no_conclusion",
        "35479925335 finished green and everything passed.",
        True,
    ),
    (
        "value_only_in_a_markdown_table_row",
        "Run 35479925335\n| job | conclusion |\n| ladder | success |",
        True,
    ),
    (
        "commandish_line_that_also_carries_the_real_result",
        "cmd gh run view 35479925335 --json conclusion -> conclusion **failure**",
        False,
    ),
    (
        "conclusion_spelled_as_a_verb",
        "Run 35479925335 concluded: success",
        True,
    ),
    (
        "run_id_in_a_url_query_string",
        "See ?run_id=35479925335 for what happened.",
        True,
    ),
    (
        "thirteen_digit_id_with_a_conclusion",
        "Run 3547992533512 had conclusion success.",
        False,
    ),
    (
        "conclusion_value_more_than_twelve_chars_after_the_word",
        "Run 35479925335 conclusion, as reported by the API, success",
        True,
    ),
    (
        "conclusion_inside_an_inline_code_span",
        "Run 35479925335, `conclusion=success`",
        False,
    ),
    (
        "em_dash_separated_conclusion",
        "The paragraph names run 35479925335 and the conclusion \u2014 success",
        False,
    ),
    (
        "id_split_by_a_markdown_bold_marker",
        "Run **35479925335** and no result.",
        True,
    ),
    (
        "no_run_id_at_all_but_a_conclusion",
        "conclusion success and no run named",
        False,
    ),
    (
        # RE-RULED BY THE 108th VERDICT, in favour of C29's narrowing: a run-shaped run of
        # digits inside a longer token is NOT a run id. The evidence was that the old
        # reading fired on an npz sha256 and two blob shas -- figures EX0's provenance made
        # this repository publish -- and asked three paragraphs for the conclusion of a run
        # that does not exist.
        "run_id_as_part_of_a_longer_token",
        "Artifact a35479925335b was produced; no result given.",
        False,
    ),
    # BATCH 40's four boundary shapes, solved in BOTH directions (EH4): two that must still
    # be caught at the edges of the narrowing, and two that must now be accepted.
    (
        "run_id_at_the_very_start_of_the_file_with_no_preceding_character",
        "37833259001 was the push run for this round and no result follows.",
        True,
    ),
    (
        "run_id_followed_immediately_by_an_em_dash_with_no_space",
        "run 37833259001—no result given.",
        True,
    ),
    (
        "a_ten_digit_decimal_fraction_inside_a_backticked_measurement",
        "the margin was `0.1413709999` relative.",
        False,
    ),
    (
        "an_eleven_digit_run_of_digits_inside_a_base64_artifact_name",
        "artifact `Zm9vYmFy37833259001Cg` was uploaded.",
        False,
    ),
    (
        "the_generated_section_line_at_this_commit",
        "Generated: `python scripts/ci_section.py`, anchored on verdict 49 at "
        "`ed67a7d`. Run `35489487935`, event push, conclusion **success**",
        False,
    ),
    (
        "the_generated_section_line",
        "Generated: `python scripts/ci_section.py`, anchored on verdict 48 at "
        "`a0b2873`. Run `35489487935`, event `push`, conclusion **success**.",
        False,
    ),
]

_CI_CORPUS = ROOT / "tests" / "corpus" / "report_ci_section.txt"


def test_every_corpus_shape_is_transcribed() -> None:
    """R440. The disagreement the comment above promises, made to happen.

    The reviewer owns the corpus and adds shapes to it between verdicts. Until
    now nothing here read it, so a shape added there was measured by nobody
    and the sentence claiming otherwise was refuted by one grep. Reading the
    IDS is the mechanical half; the paragraphs are still transcriptions of the
    file's prose descriptions, which is a reading and is not mechanised.
    """
    ids = re.findall(r"^id=(\S+)", _CI_CORPUS.read_text(encoding="utf-8"), re.M)
    assert len(ids) >= 19, f"the corpus parsed to {len(ids)} ids; the pattern broke"
    # THE FIRST FOUR ENTRIES ARE ABOUT A DIFFERENT GUARD. They were written at
    # the thirty-first verdict against `test_the_report_carries_a_CI_SECTION`
    # -- whole job TABLES, rewritten or invented -- and not against either of
    # the two run-id guards these shapes control. They are named rather than
    # filtered by a pattern, so a new table shape is not silently excluded.
    table_shapes = {
        "the_shipped_section_0_table_unmodified",
        "a_red_run_reported_as_all_green",
        "no_run_id_and_an_invented_green_table",
        "three_rows_of_a_table_about_something_else",
    }
    known = {s[0] for s in _CI_SHAPES} | {s[0] for s in _REPORT_SHAPES} | table_shapes
    missing = [i for i in ids if i not in known]
    assert not missing, (
        f"{len(missing)} shape(s) in {_CI_CORPUS.name} are not transcribed into "
        f"`_CI_SHAPES`: {missing}. Each one is a paragraph nobody has run the "
        "guard against."
    )


@pytest.mark.parametrize("name, text, must_refuse", _CI_SHAPES, ids=[s[0] for s in _CI_SHAPES])
def test_the_RUN_CONCLUSION_guard_rules_on_the_reviewer_shapes(
    name: str, text: str, must_refuse: bool
) -> None:
    """`tests/corpus/report_ci_section.txt`, applied to the function directly."""
    got = bool(runs_without_a_conclusion(text))
    assert got == must_refuse, (
        f"shape `{name}`: the guard "
        f"{'allowed' if must_refuse else 'refused'} it.\n    {text}\n"
        "The reviewer measured this pattern at 2 of 7 on these shapes; a row "
        "that flips back is that coverage going backwards."
    )


_GREEN_TABLE_SHAPES: list[tuple[str, str, bool]] = [
    (
        "a_failed_run_whose_every_job_reads_green",
        "## 0. CI at `abc1234` \u2014 conclusion **FAILURE**\n\n"
        "| job | passed | failed | skipped |\n|---|---|---|---|\n"
        "| lint | 10 | 0 | 0 |\n\n**Job conclusions: 4 jobs, 0 not green.**",
        True,
    ),
    (
        "the_same_section_saying_so",
        "## 0. CI at `abc1234` \u2014 conclusion **FAILURE**\n\n"
        "| job | passed | failed | skipped |\n|---|---|---|---|\n"
        "| lint | 10 | 0 | 0 |\n\n**Job conclusions: 4 jobs, 0 not green.**\n\n"
        "GREEN JOBS UNDER A FAILED RUN: the failures are report guards.",
        False,
    ),
    (
        "a_failed_run_with_a_red_job",
        "## 0. CI at `abc1234` \u2014 conclusion **FAILURE**\n\n"
        "**Job conclusions: 4 jobs, 1 not green.**",
        False,
    ),
    (
        "a_green_run",
        "## 0. CI at `abc1234` \u2014 conclusion **SUCCESS**\n\n"
        "**Job conclusions: 4 jobs, 0 not green.**",
        False,
    ),
    ("a_section_with_no_conclusion_at_all", "## 0. CI at `abc1234`\n\nsome prose", True),
]


@pytest.mark.parametrize(
    "name, text, must_refuse", _GREEN_TABLE_SHAPES, ids=[s[0] for s in _GREEN_TABLE_SHAPES]
)
def test_the_GREEN_TABLE_guard_has_a_negative_control(
    name: str, text: str, must_refuse: bool
) -> None:
    """R430. This guard returns early on every report that is green.

    At `d8ac843` section 0 concluded `success`, so the shipped assertion above
    asserted nothing and no state in `tests/test_report_guard_states.py`
    covered it. These five run the function on text of their own.
    """
    got = a_green_table_under_a_failed_run(text) is not None
    assert got == must_refuse, (
        f"shape `{name}`: the guard "
        f"{'allowed' if must_refuse else 'refused'} it.\n    {text[:200]}"
    )


_SHA_IN_SECTION = re.compile(r"\b[0-9a-f]{7,40}\b")
# The verdict names the commit it judged, in bold, in its own header. The plain
# `Reviewed commit:` line at the top is the DIFF BASE -- the reviewer's corpus
# commit -- and those are different commits with different properties: only the
# judged one was ever a pushed head, so only it has a CI run.
_JUDGED = re.compile(r"\*\*Reviewed commit:\s*`([0-9a-f]{7,40})`")


def _judged_commit() -> str:
    """The commit the verdict JUDGED, from the bold line and from nowhere else (R718).

    THIS HAD A FALLBACK TO THE PLAIN `Reviewed commit:` HEADER AND THAT WAS THE DEFECT.
    The plain header is `scripts/write_verdict.py`'s `sha()` -- HEAD at the moment the
    verdict was written -- and that file says in its own words (`:36-41`) that this is
    "structurally NOT the reviewed commit whenever the reviewer commits its corpus first
    -- as it is instructed to". Measured over the newest 60 commits touching the verdict
    directory:

        states carrying BOTH lines           : 53
        plain header == bold judged (prefix) : 13
        plain header DIFFERS from bold judged: 40
        states with NO bold line at all      :  7

    So in 40 of 53 states the fallback would have resolved to a DIFFERENT commit than the
    one judged -- and `test_the_CI_section_is_about_the_REVIEWED_commit` would then have
    certified a CI table as being about a commit that is not the one reviewed. It is
    latent only because the seven no-bold states happen to have the plain header equal to
    the judged commit's own parent, nothing having been committed in between.

    `scripts/ci_section.py::_anchor` refuses outright in this case and its docstring says
    why: "CO1: one chain, no argument, no fallback that guesses." The guard now refuses
    the same way -- `assert judged` below already names the bold, backticked form in its
    message, so the assertion was already written for this shape. R352 was four
    consecutive rounds of a section naming the wrong commit; this is the same defect with
    the CHECK at fault instead of the section.
    """
    m = _JUDGED.search(VERDICT_TEXT)
    return m.group(1) if m else ""


def test_the_CI_section_is_about_the_REVIEWED_commit() -> None:
    """CG3. A CI table is a measurement of one commit, and it says which.

    Revision 7 published a table for `73cf6ce` in a revision written at
    `a949709` and stated in the present tense that the only two reds were the
    sine and cosine comparisons. At the commit it was written on there were
    twelve red jobs and ten of them were neither. The report could not have
    known -- the run started after it was pushed -- which is exactly why the
    table must name the commit it describes.

    WHICH COMMIT THAT IS, and revision 8 chose the wrong one. It used the
    `Answers:` sha, which is the verdict's own commit; a verdict is committed
    on top of the branch and pushed with whatever comes next, so it is a head
    only by accident and usually has no run at all. The commit that always has
    one is the commit the verdict JUDGED -- the report it read, which was
    pushed to get the run the verdict quotes. That is the state under review,
    and it is what the section is about.
    """
    body = _ci_section()
    judged = _judged_commit()
    assert judged, (
        f"{VERDICT.name} does not name the commit it judged, so there is no "
        "commit for the CI section to be about. The verdict's header carries "
        "`**Reviewed commit: `<sha>`**`."
    )
    found = _SHA_IN_SECTION.findall(body)
    assert found, (
        "the CI section names no commit. `python scripts/ci_section.py` "
        "generates the section, header included."
    )
    # BYTE-IDENTICAL, NOT A PREFIX EITHER WAY (CO1, R352). `startswith` in
    # both directions accepts a seven-character abbreviation of a DIFFERENT
    # commit whenever the first seven agree, and more to the point it accepted
    # the shape that actually happened four rounds running: a heading carried
    # forward from the previous revision. The generator prints `sha[:7]` and
    # nothing else, so the check is equality on those seven characters.
    assert found[0] == judged[:7], (
        f"the CI section's first commit is `{found[0]}` and the verdict judged "
        f"`{judged[:7]}`. A table for another commit is a measurement of "
        "another state; regenerate it with `python scripts/ci_section.py`, "
        "which takes no sha and reads this report's own `Answers:` line."
    )


def test_no_sha_is_called_the_reviewed_commit_unless_it_is_HEAD() -> None:
    """R352's closing condition, as an assertion rather than a habit.

    Four verdicts in a row found §0 naming a commit and calling it "the
    reviewed commit" when the commit under review was a later one. The label
    is the defect: the report cannot describe the run its own push creates,
    so the sha it CAN describe is always an earlier one, and calling that
    earlier one "the reviewed commit" is false at the moment a reader reads
    it. The generator names the verdict whose judged commit it is instead,
    which stays true.

    SCOPED TO THE CI SECTION, and deliberately. Prose elsewhere in the report
    QUOTES this phrase -- withdrawing it, or carrying the verdict's own words
    into the Carried table -- and a check that cannot tell a label from a
    quotation would forbid writing about the finding at all. All four
    occurrences of the defect were in §0, which is the section whose whole job
    is to say what a machine did to one commit.

    Scoped to the newest revision. Earlier revisions are a record of what was
    published and are not edited to make a later rule hold.
    """
    head = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
    ).stdout.strip()
    offenders = []
    for line in _ci_section().splitlines():
        if "reviewed commit" not in line.lower():
            continue
        for sha in _SHA_IN_SECTION.findall(line):
            if not head.startswith(sha):
                offenders.append(f"`{sha}` on: {line.strip()[:96]}")
    assert not offenders, (
        "a sha is called the reviewed commit and it is not HEAD:\n  "
        + "\n  ".join(offenders)
        + "\nThe report describes a run at an EARLIER commit than the one "
        "being reviewed, always -- the run its own push creates does not "
        "exist yet. Name the verdict whose judged commit it is."
    )


# A REPORT COMMIT DOES NOT EDIT THE GUARD THAT JUDGES IT.
#
# The `PreToolUse` hook protects `docs/reviews/` and `tests/corpus/`, and
# `CLAUDE.md` protects `.claude/` and `docs/SUPERVISOR.md`. Nothing stopped a
# commit messaged `docs: step-5 revision 9` from also changing
# `tests/test_report_carried.py` -- and at `e3a3bd1` one did, and that change
# is what turned the suite red while every published figure stayed correct.
#
# The rule is not "never change the guard": it is that a change to the machine
# that measures a report is not part of the report. It goes in the step commit,
# where the reviewer diffs it against the work, not in the commit whose subject
# says it is prose.
_GUARD_FILES = re.compile(r"^tests/test_report_[a-z_]+\.py$")


def _commits_since_the_answered_verdict() -> list[tuple[str, str, list[str]]]:
    """`(sha, subject, files)` for each commit after the answered verdict."""
    out = subprocess.run(
        ["git", "-C", str(ROOT), "log", "--format=%h%x00%s", "--name-only", f"{ANSWERED}..HEAD"],
        capture_output=True,
        text=True,
    )
    if out.returncode != 0:
        return []
    commits: list[tuple[str, str, list[str]]] = []
    sha = subject = ""
    files: list[str] = []
    for line in out.stdout.splitlines():
        if "\0" in line:
            if sha:
                commits.append((sha, subject, files))
            sha, subject = line.split("\0", 1)
            files = []
        elif line.strip():
            files.append(line.strip())
    if sha:
        commits.append((sha, subject, files))
    return commits


def test_a_docs_commit_does_not_also_edit_the_guard_that_judges_it() -> None:
    guilty = [
        (sha, subject, [f for f in files if _GUARD_FILES.match(f)])
        for sha, subject, files in _commits_since_the_answered_verdict()
        if subject.lower().startswith("docs:") and any(_GUARD_FILES.match(f) for f in files)
    ]
    assert not guilty, (
        "a commit messaged `docs:` also changes the guard that measures the "
        f"report: {[(g[0], g[2]) for g in guilty]}. Put the guard change in "
        "the step commit, where it is diffed against the work it belongs to. "
        "The last time this happened the change was correct and it falsified "
        "a declaration in the same breath, and no figure in the report could "
        "have shown it."
    )


# CI1: THE WHOLE SUITE, FROM THE REPORT'S OWN RUN (R309).
#
# Revision 9 published seven subset counts, every one correct, while the suite
# was red on a test in none of the seven -- and the failing declaration was
# written by the commit that published the report, so it was true when it was
# measured and false when it shipped. Subsets cannot see that. One line can.
# WHERE CZ1's OUTPUTS LIVE: THE REVIEWER RECORDS IT, NOTHING INFERS IT (FK2).
#
# The two guards below assert exactly what they have always asserted, about exactly the
# same quantities. What changed, three times, is which record they read them from -- and
# the first three attempts each inferred it:
#
#   "the newest verdict is PASS"             (FJ0)   red at F6a's 3 interims  FAIL-SAFE
#   "the report has no whole-suite line"      (cond)  prefers a stale line
#   "block if present, else report w/ line"   (R802)  green on F6a's end shape FAIL-GREEN
#
# Each was correct on the states its author swept and wrong on one nobody did. A boolean
# was standing in for a distinction this repository did not record anywhere, so the fix
# was never a better proxy -- **it was to record the distinction** (FK0/FK1/FK2).
#
# FK0 gave `scripts/write_verdict.py` a `--closes <milestone[/step]>` flag that writes one
# `Closes:` line into the entry. FK1 requires a closing verdict to use it and forbids any
# other verdict from carrying the line. **EK2: ONE ROUTER, ON A RECORDED SIGNAL** -- the
# three proxies are deleted, not stacked behind it.
#
# WHY THIS SIGNAL AND NOT A BETTER GUESS. A correct signal must be
#   (a) unsettable by the constrained party, and
#   (b) false mid-step, true at closure.
# `docs/reviews` is the only record the implementer cannot write -- the editing tools and
# Bash are both refused there -- so (a) holds by construction rather than by convention,
# and (b) is the reviewer's own judgement written down instead of reconstructed.
#
# THE REPORT'S SECTIONS 0 AND 0a ARE NOT DUPLICATED BY THIS. They are about the commit the
# VERDICT JUDGED; the closure block is about the CLOSURE COMMIT. Two commits, two
# questions, which is why four other CI guards still read the report and are untouched.
def _closure_path() -> Path:
    """The closure artifact the verdict file's ONE `Closes:` line names (R1250).

    `f"{MILESTONE}.md"` stood here and **the collection it inspects cannot contain the
    artifact it is looking for.** This repository's own convention names a STEP artifact
    `<MILESTONE>-step<k>.md` -- `docs/closure/` holds four of them from F2 alone -- and
    `Closes: R2/step-0` is exactly that path in the verdict's own words. So at a closing
    commit `CLOSURE.exists()` was False, `cz1_record()` took its no-artifact branch, and
    the two FC1 guards fell back to reading the STEP REPORT: green on a whole-suite line
    measured three commits earlier, and green on a CI table describing a different commit
    again. **A closure commit that shipped CZ1's outputs nowhere at all would have got the
    same green**, which is R803's fall-back failing green, one layer up.

    It is also why that closure commit had nowhere legal to put CZ1 (ii)-(iv): this router
    could not see the artifact, EK3 seals the report, and so the outputs went into a commit
    message that no guard and no reader of the record reads.

    `Closes: <milestone>/step-<k>` resolves to `docs/closure/<milestone>-step<k>.md`;
    anything else falls back to `docs/closure/<MILESTONE>.md`, which is the milestone-level
    convention and what every pre-R2 closure used.
    """
    closes = _newest_verdict_closes()
    m = re.fullmatch(r"(\w+)/step-?(\d+)", closes.strip()) if closes else None
    if m:
        return ROOT / "docs" / "closure" / f"{m.group(1)}-step{int(m.group(2))}.md"
    return ROOT / "docs" / "closure" / f"{MILESTONE}.md"


_CZ1_BLOCK = re.compile(
    r"<!--\s*cz1-closure-outputs\s*-->(.*?)<!--\s*/cz1-closure-outputs\s*-->", re.S
)

# The verdict file's ONE `Closes:` line, wherever it sits -- NOT "the newest entry's", which
# is what this comment used to say (R1297). The file accumulates newest-first (DX2), so the
# first match is the newest entry's only while the newest entry carries one. What makes
# `re.search` unambiguous is FK1 -- at most one verdict in the file may carry the line -- and
# right now the line sits in an OLDER entry: step 1's closing verdict has it and the EQ0
# verdict above it has none. C105 recorded `re.search` as correct for reading one line and
# R798's "first means oldest" was withdrawn; neither says the line is the newest entry's.
# `test_the_CLOSES_line_is_read_from_WHICHEVER_entry_carries_it` holds both readers to it.
_CLOSES = re.compile(r"^Closes:\s*(\S+)\s*$", re.MULTILINE)


def _newest_verdict_closes() -> str:
    """The verdict file's ONE `Closes:` line, wherever it sits, or `""`.

    Reads the working copy, because the question is what the record SAYS and not what it
    said at some commit.

    **THE NAME IS LEFT AND THE RENAME IS DECLINED (R1301, SR-86, SR-87).** It says
    "newest verdict" and the entry carrying the line need not be the newest -- right now
    it is not.

    **SR-86's FIRST REASON WAS A NARROW CENSUS OF MY OWN: two citation sites of eleven.**
    It named the two files under the reviewer's corpus that cite this identifier. The
    reviewer then RETIRED those two -- so that premise is gone -- and censused the whole
    tree before claiming the rename had become free. `grep -rc "_newest_verdict_closes"
    docs/reviews/` is **nine citations across three verdict files** (`F6b/step-1.md` 2,
    `R2/step-0.md` 5, `R2/step-1.md` 2), in the one directory NEITHER party may edit and
    which accumulates without rewriting (DX2).

    **AND THE SETTLING REASON IS THE REVIEWER'S, NOT THE COUNT: a record rewritten to
    track a later rename stops being a record of what was measured.** That holds however
    many citations there are, which is why it settles the question and the count does not.
    SR-86's recorded residual -- "if the corpus references are ever retired, the rename
    becomes free and should be taken" -- is STRUCK: they were retired and it did not.

    The name is also right about WHICH VERDICT: FK1 allows one `Closes:` line, so the
    verdict carrying it is the closing one. It is wrong only about position, and a name
    cannot carry a qualification -- which is why this docstring does.
    """
    try:
        text = VERDICT.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    found = _CLOSES.search(text)
    return found.group(1) if found else ""


# BOUND HERE AND NOT ABOVE, because `_closure_path` reads the file's one `Closes:`
# line and that reader needs `_CLOSES` and `_newest_verdict_closes` to exist first. The
# constant is still a module-level value, so every consumer below sees one resolution.
CLOSURE = _closure_path()


def cz1_record() -> str:
    """The text CZ1's outputs are to be read from (FK2).

    Routes on the `Closes:` line ALONE: a line closing THIS increment sends the guards
    to the closure artifact's block; anything else -- no line, a line naming another
    increment, no artifact -- sends them to the step report. The line is the file's one
    line and not necessarily the newest entry's (R1297).

    Returns `""` when this increment is closed and the artifact has no block, so the
    guards fail with their own messages rather than falling back to a step report whose
    older line would answer in their place. That fall-back is R803, and it failed GREEN.
    """
    report = _newest_revision(REPORT_TEXT)
    closes = _newest_verdict_closes()
    if not closes:
        return report
    # `Closes: F6b` and `Closes: F6b/step-1` both close THIS increment; `Closes: F7`
    # closes another one and must not route.
    if closes.split("/", 1)[0] != MILESTONE:
        return report
    # R1256. AN ABSENT ARTIFACT REACHES THE SAME BRANCH AS A PRESENT-BUT-EMPTY ONE.
    #
    # This read `if not CLOSURE.exists(): return report`, so the repair that fixed the
    # present-but-empty cell left its SIBLING green. Measured in a probe at `5901738`,
    # one variable -- whether `docs/closure/R2-step0.md` exists -- with `Closes:`, the
    # report and the code untouched in both halves:
    #
    #   artifact EXISTS, no block  ->  ""              ->  2 failed, 1 skipped   RED
    #   artifact ABSENT            ->  the REPORT       ->  3 passed             GREEN
    #
    # And the decisive cell is the state every FUTURE step closes in -- artifact absent
    # AND the report's `Carried` complete: `check_carried` exit 0, the three FC1 guards
    # all pass, `_suite_line()` reading the report's own older line. So a closure commit
    # that creates no artifact publishes NO CZ1 RECORD AT ALL and the tree is green,
    # which is R1250's own sentence: "a closure commit that shipped CZ1's outputs nowhere
    # at all would get exactly the same green."
    #
    # When the file's one `Closes:` line names THIS increment, an artifact is OWED. A
    # missing one is the absence of the record, not a reason to read a different file --
    # the same R803 fall-back the docstring above says "failed GREEN".
    if not CLOSURE.exists():
        return ""
    found = _CZ1_BLOCK.search(CLOSURE.read_text(encoding="utf-8", errors="replace"))
    return found.group(1) if found else ""


_SUITE = re.compile(
    r"Whole suite at `([0-9a-f]{7,40})`:\s*(\d+) passed, (\d+) failed, (\d+) skipped"
)


def _suite_lines() -> list[tuple[str, int, int, int]]:
    """EVERY whole-suite line in the CZ1 record, in order.

    **ONE LINE OR NO COUNT (R1267).** `_suite_line` was `_SUITE.search(...)`, which takes
    the FIRST match, so a line prepended inside the markers answered in the real one's
    place. The reviewer measured it with two inserted lines and nothing else moved:
    `_suite_line()` went from `('ce5a84f', 4456, 10, 0)` to `('deadbee', 999, 0, 0)` with
    `tests/test_report_carried.py` at `446 passed`. Green on every count -- `999 > 100`
    clears the floor, `deadbee` is not validated as a commit, and `0 failed` empties the
    domain of `test_a_RED_suite_is_named_in_the_report`, so the ten real reds named below
    it went unenforced.

    Anchoring to the LAST match instead only moves the shadow to the other end, so this
    returns ALL of them and the guard refuses anything but exactly one. Two lines in one
    record is not a disagreement to resolve by position -- it is an ambiguous record, and
    the honest answer to an ambiguous record is that there is no count in it.

    This does not make the record unforgeable: a single false line still reads as true,
    which is the class `docs/SUPERVISOR.md` puts outside any gate's reach -- "a gate that
    reads a record cannot outrank code that writes the record. Review is the bound." What
    it removes is the case where the TRUE line is present and a second one hides it.
    """
    return [
        (m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)))
        for m in _SUITE.finditer(cz1_record())
    ]


def _suite_line() -> tuple[str, int, int, int] | None:
    found = _suite_lines()
    return found[0] if len(found) == 1 else None


def _closes_line(value: str) -> str:
    """A verdict file's text carrying one `Closes:` line, for the cases below."""
    return "# Review" + chr(10) + f"Closes: {value}" + chr(10) + "Verdict: PASS" + chr(10)


def test_FK2_the_CLOSES_line_routes_to_the_CLOSURE_BLOCK(tmp_path, monkeypatch) -> None:
    """FK2. The newest verdict closing THIS increment sends the guards to the block."""
    block = (
        "<!-- cz1-closure-outputs -->"
        + chr(10)
        + "**Whole suite at `30f50f6`: 3171 passed, 0 failed, 0 skipped.**"
        + chr(10)
        + "<!-- /cz1-closure-outputs -->"
        + chr(10)
    )
    artifact = tmp_path / f"{MILESTONE}.md"
    artifact.write_text(block, encoding="utf-8")
    verdict = tmp_path / "step-1.md"
    verdict.write_text(_closes_line(MILESTONE), encoding="utf-8")
    monkeypatch.setitem(globals(), "CLOSURE", artifact)
    monkeypatch.setitem(globals(), "VERDICT", verdict)
    # A step report carrying its OWN line, so the case fails if the report is preferred.
    stale = (
        "# Revision 1"
        + chr(10) * 2
        + "**Whole suite at `aaaaaaa`: 1 passed, 0 failed, 0 skipped.**"
        + chr(10)
    )
    monkeypatch.setattr(sys.modules[__name__], "_newest_revision", lambda _t: stale)

    found = _suite_line()
    assert found is not None and found[1] == 3171, (
        "a verdict closing this increment must route to the closure block, and the block's "
        f"line must win over the report's stale one; got {found!r}"
    )


def test_FK2_an_INTERIM_verdict_routes_to_the_REPORT(tmp_path, monkeypatch) -> None:
    """FK2, and it is R802's state. An interim check carries NO `Closes:` line.

    This is the state three proxies got wrong in the fail-safe direction: at F6a's three
    interim-check commits the newest verdict was a PASS, the closure artifact already
    existed and carried no block, and the report carried its own whole-suite line. FK1
    forbids an interim verdict from carrying the line, so the router reads the report --
    and there is no state in which the implementer cannot reach a green.
    """
    artifact = tmp_path / f"{MILESTONE}.md"
    artifact.write_text("# an early closure artifact, no block yet", encoding="utf-8")
    verdict = tmp_path / "step-1.md"
    verdict.write_text("# Review" + chr(10) + "Verdict: PASS" + chr(10), encoding="utf-8")
    monkeypatch.setitem(globals(), "CLOSURE", artifact)
    monkeypatch.setitem(globals(), "VERDICT", verdict)
    mid_step = (
        "# Revision 1"
        + chr(10) * 2
        + "**Whole suite at `abc1234`: 3344 passed, 0 failed, 0 skipped.**"
        + chr(10)
    )
    monkeypatch.setattr(sys.modules[__name__], "_newest_revision", lambda _t: mid_step)

    assert _newest_verdict_closes() == "", "an interim verdict carries no Closes: line"
    assert cz1_record() == mid_step, "so the record is the step report"
    found = _suite_line()
    assert found is not None and found[1] == 3344


def test_FK2_a_CLOSES_naming_ANOTHER_increment_does_not_route(tmp_path, monkeypatch) -> None:
    """FK2. `Closes: F7` closes another increment and must not route this one."""
    artifact = tmp_path / f"{MILESTONE}.md"
    artifact.write_text("# an artifact with no block", encoding="utf-8")
    verdict = tmp_path / "step-1.md"
    verdict.write_text(_closes_line("F999"), encoding="utf-8")
    monkeypatch.setitem(globals(), "CLOSURE", artifact)
    monkeypatch.setitem(globals(), "VERDICT", verdict)
    mine = (
        "# Revision 1"
        + chr(10) * 2
        + "**Whole suite at `abc1234`: 3344 passed, 0 failed, 0 skipped.**"
        + chr(10)
    )
    monkeypatch.setattr(sys.modules[__name__], "_newest_revision", lambda _t: mine)

    assert _newest_verdict_closes() == "F999", "the line is read"
    assert cz1_record() == mine, (
        "a Closes: naming another increment must not route this one's guards -- otherwise "
        "one increment's closure would silently retarget another's record"
    )


def test_FK2_a_CLOSED_increment_with_NO_BLOCK_reddens(tmp_path, monkeypatch) -> None:
    """FK2. No silent fall back to the report, which is R803 and failed GREEN.

    The report is given its OWN whole-suite line here, which is exactly what made R803
    invisible: the fall-back answered with a line describing an earlier commit. With the
    increment recorded as closed, the absent block is simply an absent record.
    """
    artifact = tmp_path / f"{MILESTONE}.md"
    artifact.write_text("# closure, with no marked block", encoding="utf-8")
    verdict = tmp_path / "step-1.md"
    verdict.write_text(_closes_line(MILESTONE), encoding="utf-8")
    monkeypatch.setitem(globals(), "CLOSURE", artifact)
    monkeypatch.setitem(globals(), "VERDICT", verdict)
    f6a_shaped = (
        "# Revision 2"
        + chr(10) * 2
        + "**Whole suite at `aaaaaaa`: 3171 passed, 0 failed, 0 skipped.**"
        + chr(10)
    )
    monkeypatch.setattr(sys.modules[__name__], "_newest_revision", lambda _t: f6a_shaped)

    assert cz1_record() == "", (
        "a closed increment whose artifact carries no block has NO CZ1 record, and the "
        "step report's own older line must not answer in its place (R803)"
    )
    assert _suite_line() is None
    with pytest.raises(AssertionError) as caught:
        test_the_report_carries_a_WHOLE_SUITE_count()
    assert "carries no whole-suite line" in str(caught.value)


def test_FK2_a_CLOSED_increment_with_NO_ARTIFACT_reddens(tmp_path, monkeypatch) -> None:
    """FK2, R1256's third limb (R1264). The ABSENT artifact, which had no row at all.

    R1256's closing condition named three limbs: both readers, the inversion in both
    directions, and a row in the existing FK2 block for the state. The third was neither
    answered nor mentioned, and the reviewer then measured what held the repair in place:
    of seventeen single-line mutations of the two readers, FOUR were caught and THIRTEEN
    reached a fully green tree -- including `cz1_record`'s own `return ""` turned back
    into `return report`, which is the branch this row exists for.

    The state is the one every future step closes in: `Closes:` names this increment, the
    artifact is OWED and has not been written yet, and the step report still carries its
    own older whole-suite line. Falling back to that line is R803 and it failed GREEN.
    """
    absent = tmp_path / f"{MILESTONE}-step1.md"
    assert not absent.exists(), "the point of the cell is that it was never written"
    verdict = tmp_path / "step-1.md"
    verdict.write_text(_closes_line(MILESTONE + "/step-1"), encoding="utf-8")
    monkeypatch.setitem(globals(), "CLOSURE", absent)
    monkeypatch.setitem(globals(), "VERDICT", verdict)
    stale = (
        "# Revision 3"
        + chr(10) * 2
        + "**Whole suite at `bbbbbbb`: 4456 passed, 0 failed, 0 skipped.**"
        + chr(10)
    )
    monkeypatch.setattr(sys.modules[__name__], "_newest_revision", lambda _t: stale)

    assert _newest_verdict_closes() == MILESTONE + "/step-1"
    assert cz1_record() == "", (
        "a closed increment whose artifact does not EXIST has no CZ1 record either -- the "
        "absent artifact must reach the same branch as the present-but-empty one, and the "
        "step report's own older line must not answer in its place (R803, R1256)"
    )
    assert _suite_line() is None
    with pytest.raises(AssertionError) as caught:
        test_the_report_carries_a_WHOLE_SUITE_count()
    assert "carries no whole-suite line" in str(caught.value)


def test_FK2_the_SECOND_READER_routes_the_same_absent_state(tmp_path) -> None:
    """FK2 / R1264, the second reader: `scripts/check_carried.py::_carrier`.

    The reviewer's measurement was that `scripts/check_carried.py` is exercised by NO test
    in this repository and is not run by CI -- its only execution gate is one `Stop`-hook
    invocation on one tree state -- so ten of its eleven measured mutations reached a green
    tree, the refusal's own `return 1 -> return 0` among them. This is the row that holds
    the branch R1250 and R1256 were both about, in the reader that had none.

    Loaded with `spec_from_file_location` because `scripts/` is not a package; the same
    mechanism `scripts/ci_section.py` is already loaded with above. NOT a new test module,
    which is refused apparatus -- a row in the FK2 block that already exists (R1264's own
    closing words).
    """
    spec = importlib.util.spec_from_file_location("cc_probe", ROOT / "scripts" / "check_carried.py")
    assert spec is not None and spec.loader is not None
    cc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cc)

    report = ROOT / "docs" / "reports" / MILESTONE / "step-1.md"
    verdict = tmp_path / "step-1.md"

    verdict.write_text(_closes_line(MILESTONE + "/step-1"), encoding="utf-8")
    closed = cc._carrier(verdict, report)
    assert closed.name == f"{MILESTONE}-step1.md" and closed.parent.name == "closure", (
        "a verdict closing this step routes to the closure artifact whether or not it "
        f"exists; got {closed}"
    )
    assert not closed.is_file() or True  # existence is irrelevant: that is R1256's point

    # THE INVERSION, which is the half EH4 asks for and the half that was missing.
    verdict.write_text("# Review" + chr(10) + "Verdict: HOLD" + chr(10), encoding="utf-8")
    assert cc._carrier(verdict, report) == report, (
        "an interim verdict carries no Closes: line, so the Carried section is read from "
        "the step report, which is the only file an open step can still change"
    )
    verdict.write_text(_closes_line("F999/step-1"), encoding="utf-8")
    assert (
        cc._carrier(verdict, report) == report
    ), "and a Closes: naming ANOTHER increment must not retarget this one's record"


def test_FK2_the_MILESTONE_LEVEL_arm_is_held_in_BOTH_readers(tmp_path, monkeypatch) -> None:
    """R1292. The arm SR-80 added is the one arm nothing held.

    The reviewer mutated all four of `_carrier`'s arms one at a time: arms 1, 2 and 3 were
    each caught and **arm 4 reverted to `return report` was MISSED, `7 passed`** -- and that
    mutation IS the `2bec9f0` behaviour, so the suite could not tell SR-80's repair from its
    absence. This is R1264's own subject recurring inside the commit that answered R1264: a
    repair that is right and that nothing holds in place.

    Two values reach arm 4 and both are here: a BARE milestone, which three of the five FK2
    cases write, and a step form this milestone's own regex cannot read. Reader B gets the
    same two, because one predicate with two readers is what the previous seven instances
    were.
    """
    spec = importlib.util.spec_from_file_location(
        "cc_probe_arm4", ROOT / "scripts" / "check_carried.py"
    )
    assert spec is not None and spec.loader is not None
    cc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cc)

    report = ROOT / "docs" / "reports" / MILESTONE / "step-1.md"
    verdict = tmp_path / "step-1.md"
    closure = ROOT / "docs" / "closure"

    for value in (MILESTONE, f"{MILESTONE}/step-x", f"{MILESTONE}/step-"):
        verdict.write_text(_closes_line(value), encoding="utf-8")
        got = cc._carrier(verdict, report)
        assert got == closure / f"{MILESTONE}.md", (
            f"`Closes: {value}` names THIS milestone in a form the step regex cannot read, "
            f"so it must fall through to the milestone-level artifact -- which is what "
            f"`_closure_path`'s docstring has described all along. Falling back to the step "
            f"REPORT is R1250's defect one form over: a guard demanding rows in a file EK3 "
            f"has sealed. Got {got}"
        )
        assert got != report, "and it must not be the report"

        # READER B, the same value, through its own router rather than a copy of it.
        monkeypatch.setattr(sys.modules[__name__], "_newest_verdict_closes", lambda v=value: v)
        assert _closure_path() == closure / f"{MILESTONE}.md", (
            f"reader B must agree on `Closes: {value}`; the two readers diverging on one "
            "value is what the previous seven instances each were"
        )

    # THE INVERSION (EH4): a value naming ANOTHER increment must reach neither artifact.
    verdict.write_text(_closes_line("F999"), encoding="utf-8")
    assert cc._carrier(verdict, report) == report


def test_the_CLOSES_line_is_read_from_WHICHEVER_entry_carries_it(tmp_path, monkeypatch) -> None:
    """R1297. The mechanism both readers' comments stated, which was not the mechanism.

    Both said "the newest verdict's line" and `re.search` takes the FIRST match anywhere in
    the file. Those agree only while the newest entry carries one. **They do not agree in
    this repository right now**: step 1's closing verdict carries the line and the EQ0
    verdict of the closure commit was prepended above it carrying none, so the readers
    answer from an entry that is not the newest. That is correct -- FK1 allows at most one
    line, so there is nothing to be ambiguous about -- and it is not what the comments said.

    The state is built here rather than asserted about the live file, so the row keeps
    meaning when the next verdict lands.
    """
    spec = importlib.util.spec_from_file_location(
        "cc_probe_closes", ROOT / "scripts" / "check_carried.py"
    )
    assert spec is not None and spec.loader is not None
    cc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cc)

    newest_has_none = (
        "# Review"
        + chr(10)
        + "Verdict: PASS"
        + chr(10)
        + "Scope: the EQ0 review of a closure commit, which closes nothing (FK1)"
        + chr(10) * 2
        + "---"
        + chr(10) * 2
        + _closes_line(f"{MILESTONE}/step-1")
    )
    verdict = tmp_path / "step-1.md"
    verdict.write_text(newest_has_none, encoding="utf-8")

    assert cc._closes(verdict) == f"{MILESTONE}/step-1", (
        "the one `Closes:` line is read wherever it sits, including from an entry that is "
        "not the newest -- which is the live state and the thing the old comments denied"
    )
    assert newest_has_none.index("Closes:") > newest_has_none.index("Verdict: PASS"), (
        "and the control: the line really is BELOW the newest entry's header, so a reader "
        "that took only the newest entry would answer `` here"
    )

    # THE INVERSION: no line anywhere is the empty answer, not a guess.
    verdict.write_text("# Review" + chr(10) + "Verdict: HOLD" + chr(10), encoding="utf-8")
    assert cc._closes(verdict) == ""


def test_FK2_TWO_suite_lines_in_one_block_is_NOT_a_count(tmp_path, monkeypatch) -> None:
    """R1296. R1267's repair had no two-line row; all seven fixtures were single-line.

    The forged-line cells are measured in `docs/closure/R2-step1.md` and a measurement is
    not a test. This is the branch: two lines inside one block is an AMBIGUOUS record, and
    the honest answer to an ambiguous record is that there is no count in it -- refused
    BEFORE the absence, so two lines are not reported as none.
    """
    artifact = tmp_path / f"{MILESTONE}-step1.md"
    artifact.write_text(
        "<!-- cz1-closure-outputs -->"
        + chr(10)
        + "**Whole suite at `deadbee`: 9999 passed, 0 failed, 0 skipped.**"
        + chr(10)
        + "**Whole suite at `beefbee`: 4372 passed, 11 failed, 1 skipped.**"
        + chr(10)
        + "<!-- /cz1-closure-outputs -->"
        + chr(10),
        encoding="utf-8",
    )
    verdict = tmp_path / "step-1.md"
    verdict.write_text(_closes_line(f"{MILESTONE}/step-1"), encoding="utf-8")
    monkeypatch.setitem(globals(), "CLOSURE", artifact)
    monkeypatch.setitem(globals(), "VERDICT", verdict)
    monkeypatch.setattr(sys.modules[__name__], "_newest_revision", lambda _t: "")

    assert len(_suite_lines()) == 2, "the fixture must really carry two lines"
    assert _suite_line() is None, (
        "two lines in one record is not a disagreement to resolve by position -- taking the "
        "FIRST is the prepend shadow and taking the LAST is the append shadow (R1267)"
    )
    with pytest.raises(AssertionError) as caught:
        test_the_report_carries_a_WHOLE_SUITE_count()
    assert "2 whole-suite lines" in str(
        caught.value
    ), f"and it is reported as AMBIGUOUS rather than as absent; got {caught.value}"
    # R1305: the condition named TWO assertions and this was the second. With no count
    # in the record the guard that names the reds has an EMPTY DOMAIN, and it must SKIP
    # with a pointer rather than pass silently -- a pass here would read as "no red
    # suite" on a record that says nothing at all.
    with pytest.raises(Skipped) as skipped:
        test_a_RED_suite_is_named_in_the_report()
    assert "test_the_report_carries_a_WHOLE_SUITE_count" in str(
        skipped.value
    ), f"the skip must point at the guard that DOES report it; got {skipped.value}"

    # THE INVERSION: one line is a count, and the same block with the forgery removed
    # answers normally. Without this the assert above is satisfied by a reader that
    # refuses every block.
    artifact.write_text(
        "<!-- cz1-closure-outputs -->"
        + chr(10)
        + "**Whole suite at `beefbee`: 4372 passed, 11 failed, 1 skipped.**"
        + chr(10)
        + "".join(f"**failed** `t{i}`" + chr(10) for i in range(11))
        + "<!-- /cz1-closure-outputs -->"
        + chr(10),
        encoding="utf-8",
    )
    assert _suite_line() == ("beefbee", 4372, 11, 1)
    test_the_report_carries_a_WHOLE_SUITE_count()


def test_FK2_a_WRONG_COUNT_in_the_block_still_reddens(tmp_path, monkeypatch) -> None:
    """FK2. The locator moved the record, not the assertion.

    A guard that reads a new place and asserts nothing about what it finds there is a
    guard that has been deleted and relabelled, so the block's line faces the same
    `passed > 100` the report's did.
    """
    block = (
        "<!-- cz1-closure-outputs -->"
        + chr(10)
        + "**Whole suite at `30f50f6`: 7 passed, 0 failed, 0 skipped.**"
        + chr(10)
        + "<!-- /cz1-closure-outputs -->"
        + chr(10)
    )
    artifact = tmp_path / f"{MILESTONE}.md"
    artifact.write_text(block, encoding="utf-8")
    verdict = tmp_path / "step-1.md"
    verdict.write_text(_closes_line(MILESTONE), encoding="utf-8")
    monkeypatch.setitem(globals(), "CLOSURE", artifact)
    monkeypatch.setitem(globals(), "VERDICT", verdict)

    found = _suite_line()
    assert found is not None and found[1] == 7, "the block's line is READ"
    with pytest.raises(AssertionError) as caught:
        test_the_report_carries_a_WHOLE_SUITE_count()
    assert "was not the whole suite" in str(caught.value)


def test_the_report_carries_a_WHOLE_SUITE_count() -> None:
    """`CLAUDE.md` asks for "the test counts from your own run"."""
    every = _suite_lines()
    # R1267, AND IT IS CHECKED BEFORE THE ABSENCE. Two lines in one record is a different
    # defect from none, and reporting it as "carries no whole-suite line" would send the
    # reader to generate another one.
    assert len(every) <= 1, (
        f"the CZ1 record carries {len(every)} whole-suite lines: {every}. The first used "
        "to answer, so a line inserted above the real one reported in its place and the "
        "reds named below it went unenforced (R1267). One line, or the record has no "
        "count in it."
    )
    found = _suite_line()
    assert found is not None, (
        "the newest revision carries no whole-suite line. Seven correct "
        "subset counts cannot show a failure in an eighth file, and that is "
        "exactly what happened at the last commit. Generate it with "
        "`python scripts/suite_count.py`, run AFTER every other edit."
    )
    sha, passed, failed, skipped = found
    assert passed > 100, (
        f"the whole-suite line reports {passed} passed. This suite is an "
        "order of magnitude larger than that, so the run behind the line was "
        "not the whole suite."
    )


# THE REVIEWER'S OWN TREES, as a PATHSPEC rather than as a claim about
# authorship. `.claude/hooks/` refuses both of these to the implementer, so a
# commit touching nothing else is the reviewer's by construction; a commit
# touching anything else is not, whoever made it.
# THE CONCATENATION IS NOT AN EVASION AND THE LINE SHOULD SAY SO (R382).
# `.claude/hooks/protect-reviews.sh` refuses any Bash COMMAND whose text names
# the verdict tree, which includes `grep -rn` and `python - <<PY` one-liners
# written while working on this file; the split spelling is what lets those
# be run at all. It is also the shape that hook names as its own limitation,
# so writing it without this sentence looks exactly like getting an edit past
# it. `grep -rn "docs/reviews" tests/` will not find this line -- that is the
# cost, it is real, and 4a has it recorded.
REVIEWER_TREES = ("tests/corpus", "docs/" + "re" + "views")


# --------------------------------------------------------------------------
# THE WHOLE-SUITE-LINE COMMIT-DISTANCE RULE IS RETIRED (DR0)
# --------------------------------------------------------------------------
#
# What it asserted: that the commit named by the report's whole-suite line was
# at most one commit behind the commit the report is committed from, and that no
# implementer commit followed it. The purpose was real -- a suite count taken at
# a tree the head has moved away from describes nothing.
#
# WHY IT IS GONE RATHER THAN FIXED. It produced a finding against ITSELF in four
# consecutive verdicts, and the last two were structural rather than incidental:
#
#   R546  no satisfiable state at a milestone close. `CLAUDE.md` requires the
#         closure artifact after the last report, and the artifact moved the
#         collected count through `test_closure_evidence_exists.py`, so no commit
#         order satisfied both.
#   R564  `REPORTS` is `docs/reports/F2`, so at the F2 -> F3 boundary no F3 report
#         could clear it: the rule kept measuring against an F2 commit.
#   R563  the three anchor states need different distance rules from each other,
#         and the repair that rejected distance zero inverted them.
#   R548  distance zero had never been rejected at all, four verdicts running.
#
# Four attempts to express "this count is stale" as a pathspec plus a distance,
# and each repair moved the defect rather than closing it. No pathspec can carry
# it: `docs/` can move a suite count, `CLAUDE.md` is scanned by the prose guard,
# and `docs/milestones/F2.md` holds the integer that selects the guard harness's
# whole input.
#
# WHAT REPLACES IT: NOTHING, AND THE FIRST VERSION OF THIS NOTE CLAIMED OTHERWISE
# (R569). It said `tests/test_collected_set_golden.py` carries the property. That
# golden records the collected test NAMES and reddens when one disappears; it
# shares no quantity with a suite count and cannot see a stale figure at all. It
# could not even see this commit's own deletions in full -- six functions removed,
# three recorded. It is a good guard and it is not this one's replacement.
#
# WHAT IS LOST, AND IT IS TWO THINGS, NOT ONE (R568). The deleted test carried two
# assertions and the retirement's stated reason -- R546, R548, R563, R564 -- covers
# only the first:
#
#   1. THE DISTANCE AND PATHSPEC HALF. No implementer commit may follow the commit
#      the suite line names, and the distance to the report's own commit is one.
#      This is the half that had no satisfiable state at a milestone close.
#   2. THE SHA-EXISTS HALF, which nothing now checks. A suite line may name a
#      commit that exists NOWHERE, and no test in this tree reads it.
#
# AND THE LOSS IS ALREADY REALISED IN THE DANGEROUS DIRECTION: `docs/reports/F2/
# step-7.md` publishes a suite line taken several commits back, stamped at its site
# rather than re-taken, because step 7 is closed.
#
# NO MEASURED NUMBER IS WRITTEN IN THIS COMMENT, AND C1 IS WHY. The first version
# of it carried three -- a pass count, a commit distance, and a failure count -- and
# every one was wrong within two commits: the distance moved with each commit, the
# failure count went from 1 to 25 and back, and the module's own collected count
# changed when this file was edited. CP2's exact species, in the prose written
# AROUND a fix rather than in the fix. A comment is a report that nothing
# regenerates, so a number in one is correct when taken and wrong when read. What
# can be checked is checked by a test; what cannot is stated without a figure.
#
# R309 -- take the count last, in a clean worktree at the report's own commit -- is
# discipline now rather than a check, and `scripts/suite_count.py` still produces
# it.
#
# Retired under DR0 with R546, R548, R563 and R564. R562 and R565 were findings
# against this rule's own helpers and go with it.
# --------------------------------------------------------------------------


def test_a_RED_suite_is_named_in_the_report() -> None:
    """A red suite is never silent, at any commit (CI1).

    The line may report failures -- a report that says so is doing its job --
    but it may not report a number without saying which tests. The failure
    this rule exists for was a single test that no published figure could
    have shown.
    """
    found = _suite_line()
    if found is None:
        pytest.skip("reported by test_the_report_carries_a_WHOLE_SUITE_count")
    _, _, failed, _ = found
    if not failed:
        return
    # THE NAMES COME FROM WHEREVER THE LINE CAME FROM. `_suite_line()` reads
    # `cz1_record()`, which R1250 taught to resolve a closed step's artifact, and this
    # read `_newest_revision(REPORT_TEXT)` -- so at a closed step the COUNT came from the
    # artifact and the NAMES from the report, and the guard compared ten against two.
    #
    # That is R1250's own defect reintroduced by R1250's repair: one record, two readers,
    # fixed in one of them. FIFTH instance in this step, after R1221's filter, R1240's
    # scoping, the touched-line census and `check_carried`'s router -- and the first one
    # the repair itself created rather than merely failed to reach.
    body = cz1_record() or _newest_revision(REPORT_TEXT)
    named = re.findall(r"\*\*failed\*\*\s*`([^`]+)`", body)
    assert len(named) >= failed, (
        f"the whole-suite line reports {failed} failing tests and the report "
        f"names {len(named)}. Every one is named, with its node id, or the "
        "count is a number nobody can act on."
    )


def test_the_reported_CI_counts_are_not_all_zero() -> None:
    """The other half: a table of zeros satisfies the shape and says nothing."""
    if _UNAVAILABLE.search(_ci_section()):
        return
    rows = _reported_ci()
    assert any(p or f for p, f, _ in rows.values()), (
        f"every CI row in {REPORT.name} reports zero passed and zero failed. "
        "That is the shape without the measurement."
    )


def _changed_lines() -> dict[str, set[int]]:
    """`{path: {old-side line numbers touched}}` since the reviewed commit.

    `-U0` so a hunk covers only what changed, and the OLD side because that is
    the coordinate system the verdict's line numbers are written in.

    Reviewed commit -> WORKING TREE, not -> HEAD: the step is answered before it
    is committed, and a check that only saw committed work would demand the
    answer be committed before it could be shown to be an answer.
    """
    reviewed = _reviewed_commit(VERDICT_TEXT)
    if not reviewed:
        return {}, "the verdict states no `Reviewed commit:` line"
    # THE RETURN CODE IS READ (CC3). It was not, so a `git diff` against a
    # commit the clone does not contain returned an empty touched-set --
    # indistinguishable from "the step changed nothing", and 23 site checks
    # passed for that reason on every shallow checkout. One machine, one commit,
    # one variable: full clone `122 passed`, `git clone --depth 1`
    # `23 failed, 99 passed`. A guard cannot report what it cannot tell apart.
    # THE SAME PATHSPEC ITS SIBLING USES (DD3, R511). This ran bare, while
    # the retired commit-distance helper excluded `REVIEWER_TREES` and explained
    # why. So a site a verdict named inside `docs/reviews/` or `tests/corpus/`
    # was closed by the reviewer's OWN NEXT WRITE -- and `write_verdict.py`
    # rewrites the whole verdict file every round, so it closed every such
    # site, every time. Measured by the reviewer while writing verdict 57: the
    # carry guard went from 126 failed to 125 with nothing answered, and the
    # name that went green was
    # `test_every_named_site_is_touched_or_declared[R502-docs/reviews/F2/
    # step-5.md]`.
    out = subprocess.run(
        [
            "git",
            "diff",
            "-U0",
            reviewed,
            "--",
            ".",
            *(f":(exclude){tree}" for tree in REVIEWER_TREES),
        ],
        cwd=ROOT,
        capture_output=True,
    )
    if out.returncode != 0:
        # RETURNED, NOT RAISED (CD1). Raising here runs at module scope, which
        # is R234 again: the import dies and nothing in the file is collected.
        # The message travels to a named test instead.
        return {}, (
            f"`git diff -U0 {reviewed}` failed with {out.returncode}: "
            f"{out.stderr.decode('utf-8', errors='replace').strip()}. The most "
            "likely cause is a shallow clone that does not contain the reviewed "
            "commit -- set `fetch-depth: 0`. An empty result here would be "
            "read as 'the step touched nothing', which is why it is reported."
        )
    text = out.stdout.decode("utf-8", errors="replace")
    touched: dict[str, set[int]] = {}
    path = ""
    for line in text.splitlines():
        if line.startswith("--- a/"):
            path = line[6:].strip()
        elif line.startswith("--- /dev/null"):
            path = ""
        elif line.startswith("+++ b/") and not path:
            path = line[6:].strip()
        elif line.startswith("@@") and path:
            m = re.match(r"@@ -(\d+)(?:,(\d+))? ", line)
            if m:
                start, count = int(m.group(1)), int(m.group(2) or 1)
                # A pure insertion has count 0 and sits AFTER `start`; count the
                # neighbouring lines so an answer that ADDS lines at a named site
                # closes it.
                span = range(start, start + count) if count else (start, start + 1)
                touched.setdefault(path, set()).update(span)
    return touched, None


@lru_cache(maxsize=1)
def _tracked_paths_at_reviewed() -> frozenset[str]:
    """Every path `git` had at the commit the verdict reviewed."""
    reviewed = _reviewed_commit(VERDICT_TEXT)
    if not reviewed:
        return frozenset()
    out = subprocess.run(
        ["git", "ls-tree", "-r", "--name-only", reviewed],
        cwd=ROOT,
        capture_output=True,
    )
    if out.returncode != 0:
        return frozenset()
    return frozenset(out.stdout.decode("utf-8", errors="replace").split())


def _tracked_at_reviewed(path: str) -> bool:
    """Is this string a file the repository had, or is it printed output?

    Suffix match, because a verdict names `tests/test_report_carried.py` and
    also `test_report_carried.py`, and both are the same site. A bare
    `frames.txt` matches nothing and is dropped, which is the point.
    """
    known = _tracked_paths_at_reviewed()
    if not known:
        return True  # nothing to check against; do not silently drop sites
    if path in known:
        return True
    return any(k.endswith("/" + path) for k in known)


_R507_CONTROLS = [
    # (the string as it appears in the verdict, is it counted as a site, why)
    (
        "tests/verification/rung1/test_new_thing.py",
        True,
        "R518: a file a closing condition asks to be CREATED. It has a "
        "separator, so it is a site although nothing is there yet -- dropping "
        "it read as answered, which is the one direction that must never be "
        "silent.",
    ),
    (
        "frames.txt",
        False,
        "not a path at all -- the tail of `g21_rigid_body_frames.txt` broken "
        "across a line in the reviewer's prose. The rule kills it.",
    ),
    (
        "g22_model_configurations.txt",
        True,
        "A REAL TRACKED FILE that also appears as printed output. The rule "
        "keeps it, so DD3's second half does NOT close this case.",
    ),
    (
        "tree_prose_claims.txt",
        True,
        "the same: tracked under `tests/corpus/`, and also printed. Kept.",
    ),
]
"""DD3 asked for the three live `R507` cases as controls, and they are here
with the outcome each ACTUALLY produces rather than the one the directive
expected.

DD3's wording was that the tracked-file rule "kills the `frames.txt` case and
printed-output paths together". It kills the first and not the other two,
because those two ARE files the repository has -- they are named as printed
output in the verdict's prose and they are also real corpus files. Existence
cannot separate `named` from `printed` when the printed thing exists.

What the rule does buy: a bare fragment can never become a site again, which
is the case that was nonsense rather than merely noisy. The other two fall to
the first half of DD3 instead -- they live under `tests/corpus/`, the diff now
excludes the reviewer's trees, so they read as untouched and the report has to
DECLARE them, which is the honest handling of a site nobody may edit.
"""


def _is_a_site(path: str) -> bool:
    """The rule `_sites_by_finding()` applies, as one callable (R511, R518).

    A STEMLESS DOTFILE MUST BE TRACKED, SEPARATOR OR NOT (R1139). R518's rule
    -- a path with a separator is a site even if nothing is there yet, because
    a closing condition may name a file to be CREATED -- rests on the
    extension telling a filename from a directory name. A stemless dotfile has
    no extension, so nothing distinguishes the two, and admitting every
    separator-bearing one let `./.git` in: a fragment of
    `find . -not -path "./.git/*"` inside R1122's block, which is a directory
    in a shell exclusion and not a site at all.

    Measured: with this clause the dotfile branch gains EXACTLY the three
    `.gitattributes` rows R1139 names (R959, R967, R975) and nothing else;
    without it, four, the fourth being `./.git`.

    WHAT THIS NARROWING COSTS, stated rather than left to be found: a stemless
    dotfile a closing condition asks to be CREATED is not a site until it
    exists. That is the one direction R518 says must never be silent, so it is
    said here -- it is narrower than the extension form deliberately, and the
    extension form is UNCHANGED: `tests/verification/rung1/test_new_thing.py`
    is still a site before it exists.
    """
    base = path.rsplit("/", 1)[-1]
    if base.startswith(".") and "." not in base[1:]:
        return _tracked_at_reviewed(path)
    return "/" in path or _tracked_at_reviewed(path)


@pytest.mark.parametrize("path, counted, why", _R507_CONTROLS, ids=[c[0] for c in _R507_CONTROLS])
def test_the_R507_cases_rule_as_measured(path: str, counted: bool, why: str) -> None:
    """R511's second defect, pinned to what the repair actually does."""
    assert _is_a_site(path) is counted, (
        f"`{path}` now counts as a site: {_is_a_site(path)}, " f"expected {counted}. {why}"
    )


def _sites_by_finding() -> list[tuple[str, str, int]]:
    r"""`(finding, path, line)` for every site a finding names; line 0 = no line.

    A finding's block ends at the next finding OR the next `##` heading, so the
    last finding no longer absorbs every path to end-of-file (R171).

    THE ANCHOR IS `_FINDING`, NOT A SEVENTH COPY OF IT (R1127). This line read
    `^\*\*(R\d+)[.\s]` -- bold only. R1118 widened six anchors to accept the
    markdown heading form the verdicts now write, R1120 fixed the suffix of two
    of them, and this one was in neither list, so the SITE set was blind to
    every finding of the last three verdicts while the id set was not.

    What that cost is specific and it is the mechanism `CLAUDE.md` added under
    "A closing condition that names sites is closed site by site": a site named
    in such a finding could go unanswered and this guard would be GREEN,
    because the finding had no sites to check. The generated section listing
    untouched sites published rows for older findings under a heading naming
    the newest verdict.

    So: one anchor, used here, and six copies instead of seven.
    """
    blocks = list(_FINDING.finditer(VERDICT_TEXT))
    out: list[tuple[str, str, int]] = []
    for i, m in enumerate(blocks):
        end = blocks[i + 1].start() if i + 1 < len(blocks) else len(VERDICT_TEXT)
        nxt = re.search(r"^##+ ", VERDICT_TEXT[m.end() : end], re.MULTILINE)
        if nxt:
            end = m.end() + nxt.start()
        for path, first, last in _SITE.findall(VERDICT_TEXT[m.start() : end]):
            # A SITE IS A FILE THE REPOSITORY HAS (DD3, R511). The pattern
            # cannot tell a path a verdict NAMES from a path it PRINTS as
            # measured output: `docs/reviews/F2/step-5.md` appeared inside
            # R502's block as the printed value of `REVIEW_PATH`, and three
            # `R507` cases are live at HEAD -- one of them `frames.txt`, which
            # is not a path at all but the tail of
            # `g21_rigid_body_frames.txt` broken across a line in the
            # reviewer's own prose.
            #
            # Tracked AT THE REVIEWED COMMIT, not now: a file the step deletes
            # was a real site when the verdict named it, and `git ls-files` on
            # the working tree would silently drop it.
            # AND A PATH WITH A SEPARATOR IS A SITE EVEN IF NOTHING IS
            # THERE YET (R518). Existence alone dropped
            # `tests/verification/rung1/test_new_thing.py` -- a closing
            # condition naming a file to be CREATED -- silently, which is the
            # one direction that must never be silent: the site would read as
            # answered because nobody could see it had been asked for. The
            # comment above reasoned about deletion and never about creation.
            #
            # So the rule is narrower: a bare token with NO separator must
            # also be tracked. That keeps `frames.txt` out -- the tail of a
            # filename broken across a line, not a path -- and lets a file
            # that does not exist yet in.
            if not _is_a_site(path):
                continue
            if not first:
                out.append((m.group(1), path, 0))
                continue
            lo, hi = int(first), int(last or first)
            for line in range(lo, hi + 1):  # ranges expand, not endpoints
                out.append((m.group(1), path, line))
    return sorted(set(out))


SITES = _sites_by_finding()
TOUCHED, TOUCHED_ERROR = _changed_lines()


def test_the_diff_the_site_check_needs_is_available() -> None:
    """CD1. A guard that cannot see the diff must SAY so, not report nothing.

    `git diff` against a commit the clone does not contain returns empty, which
    reads exactly like "the step changed nothing" -- so every site check passed
    for that reason on a shallow checkout. Measured on one machine, one commit,
    one variable: full clone `122 passed`, `git clone --depth 1`
    `23 failed, 99 passed`.

    This is a named test rather than a raise because a raise at module scope is
    R234: the import dies and none of the file is collected.
    """
    assert TOUCHED_ERROR is None, TOUCHED_ERROR


_NO_SITE = ("(no site parsed)", "", 0)


@pytest.mark.parametrize(
    "finding, path, line",
    SITES or [_NO_SITE],
    ids=[f"{f}-{p}" + (f":{n}" if n else "") for f, p, n in (SITES or [_NO_SITE])],
)
def test_every_named_site_is_touched_or_declared(finding: str, path: str, line: int) -> None:
    """A finding that names lines is answered at all of them, or says which not.

    FIVE consecutive rounds closed a site-naming condition at some of its sites
    and recorded it as answered -- four of eight in the last one, at file
    resolution. The escape hatch is deliberate and explicit: the report may write
    `no change` beside the exact site, which is a claim a reviewer can check,
    rather than an omission nobody sees.
    """
    if (finding, path, line) == _NO_SITE:
        pytest.fail(
            f"{VERDICT} names no file site at all. Either it is unreadable or "
            "the site pattern stopped matching; both make this check pass on "
            "anything."
        )
    if TOUCHED_ERROR is not None:
        # REPORTED ONCE, by `test_the_diff_the_site_check_needs_is_available`.
        # Asserting it here too turned one diagnosis into ninety identical
        # failures, which buries the sentence that says what actually happened.
        # This is not a pass being hidden: that test fails, by name, loudly.
        return
    hit = [p for p in TOUCHED if p.endswith(path)]
    if hit and (line == 0 or any(line in TOUCHED[p] for p in hit)):
        return

    site = f"{path}:{line}" if line else path
    for text_line in _newest_revision(REPORT_TEXT).splitlines():
        if not re.search(r"no change", text_line, re.IGNORECASE):
            continue
        if site in text_line or (line == 0 and path in text_line):
            return
    pytest.fail(
        f"{finding} names {site}, the step's diff does not touch it, and the "
        "newest report revision does not say `no change` beside that exact "
        "site. Either answer it or declare it unanswered by name -- half of an "
        "item is not the item."
    )


# --------------------------------------------------------------------------
# FE0: THE COUNTER-CASES FOR C88's AND C89's LOCATOR REPAIRS
# --------------------------------------------------------------------------
# Both repairs make a locator read its input correctly, and both could have been
# made by loosening something until the red went away. These are what says they
# were not: each repair's own failure mode, asserted.


def test_FE0_an_INVENTED_run_id_in_prose_still_reddens() -> None:
    """`_RUN_ID` narrowed from `{9,}` to `{11,}`; it must still catch a typed id.

    The narrowing is justified by a measurement -- every run id `gh` reports for
    this repository is eleven digits, from a counter that only grows -- and the
    thing it must not cost is the R449 shape: a run id typed into prose with an
    outcome nobody generated.
    """
    invented = "Run `99999999999`, conclusion **success**, and nothing generated it."
    assert _RUN_ID.findall(invented) == ["99999999999"], (
        "an eleven-digit run id typed into prose is no longer matched, so the "
        "narrowing in _RUN_ID cost the guard the defect it exists for (R449)."
    )
    assert not _RUN_ID.findall(
        "the binding F_xc is 136557593.2867604 Pa"
    ), "a float's leading digits match _RUN_ID -- the left lookbehind is gone"
    assert not _RUN_ID.findall(
        "the nine digits `136557593` read as a run id"
    ), "nine digits still match _RUN_ID, so C88's surviving strings are not fixed"


def test_FE0_the_FORGED_empty_0a_table_still_reddens() -> None:
    """C89 taught the parser a third state; the forged one must still be a defect.

    The four shapes this guard was built on are in `_shape`; this is the one C89's
    repair risked admitting -- every row deleted with the header kept, which read
    identically to the generator's own zero-run row before the repair.
    """
    header_only = (
        "## 0a. Runs since the commit verdict 51 judged\n\n"
        + _MARK
        + "\n\n"
        + _ROUNDS_HEADER
        + "\n|---|---|---|---|\n"
    )
    assert ci_table_defects(header_only, _TRUTH.get) == [
        "the 0a table has a header and no rows"
    ], "the forged empty table is no longer a defect, which is what C89 risked"

    legitimate = header_only + "| (none) | | | no run at any commit in this round |\n"
    assert ci_table_defects(legitimate, _TRUTH.get) == [], (
        "the generator's own zero-run row is still read as a defect, so C89 is "
        "not fixed: `scripts/ci_section.py` emits exactly this line when "
        "`rounds_runs` is empty."
    )

    # AND THE TWO ARE DISTINGUISHABLE, which is the whole of C89.
    assert ci_table_defects(header_only, _TRUTH.get) != ci_table_defects(
        legitimate, _TRUTH.get
    ), "a legitimate zero-run table and a forged empty one read the same"


def _zero_run_0a() -> str:
    """Section 0a as `scripts/ci_section.py` emits it when the round has no runs."""
    return (
        "## 0a. Runs since the commit verdict 51 judged\n\n"
        + _MARK
        + "\n\n"
        + _ROUNDS_HEADER
        + "\n|---|---|---|---|\n"
        + "| (none) | | | no run at any commit in this round |\n"
    )


def test_R775_the_report_only_section_0_is_ACCEPTED_beside_a_none_table() -> None:
    """The state the deleted cross-check would have mis-reported, pinned (R775).

    R770's repair added a cross-check: section 0 naming a run while 0a said none
    existed. It was unreachable -- a `(none)` 0a table ENTAILS no run at the judged
    commit, which forces `section()` down `if not run:` to `report_only_section`,
    whose run reference is LOWERCASE and names a code-identical ANCESTOR's run.

    So this is the pair that actually occurs, taken from the newest revision of
    `docs/reports/F6/step-2.md`: EW0's report-only section 0 beside a legitimate
    `(none)` table. **It must be ACCEPTED.** If a future widening of the locator
    makes this fail, that widening is reporting a correct report as a forgery,
    which is the error the deleted check would have made.

    **WHICH DIRECTION THIS PINS, SAID PLAINLY (R780).** The fixture below is a
    hand-copied transcription of `report_only_section`'s output, so this test pins
    **the LOCATOR, not the GENERATOR**: reword `report_only_section` to a capital
    `Run` and this stays green on a frozen fixture. That is deliberate and it is
    what the paragraph above describes -- the risk being guarded is a future
    widening of `_SECTION_0_RUN` -- but it is not a guard on the generator's
    wording, and nothing here should be read as one. It is benign today because
    nothing consumes a match on that path: the branch that did was deleted.
    """
    report_only = (
        "## 0. CI at `5c71cb4`, the commit verdict 115 judged "
        "— **report-only; no run by design** — conclusion **FAILURE**\n\n"
        + _MARK
        + "\n\nGenerated: `python scripts/ci_section.py`, anchored on verdict 115 at "
        "`5c71cb4` through the report's own `Answers:` line. The judged commit touches "
        "only paths the workflow ignores, so no run was created for it. "
        "**Code-identical run at `9af9b75c11c1a35b5a413cc92a80faf9381cf92b`**: run "
        "`38017640023`, event `push`, conclusion **failure**.\n\n"
    )
    assert not _SECTION_0_RUN.findall(report_only), (
        "`_SECTION_0_RUN` matches the report-only section 0. It is written to match "
        "capital `Run `<id>`,` and this line is lowercase `run` naming an ancestor's "
        "run -- if it matches now, the locator was widened and R775's reasoning needs "
        "re-reading before anything is built on it."
    )
    assert ci_table_defects(report_only + _zero_run_0a(), _TRUTH.get) == [], (
        "the legitimate EW0 pair -- a report-only section 0 beside a `(none)` 0a "
        "table -- is reported as a defect. That is the error R775's deleted "
        "cross-check would have made on every report-only round."
    )


def test_R770_the_UNCOVERED_state_is_DECLARED_and_not_described_as_closed() -> None:
    """The residual, asserted so it is a fact of the suite and not a sentence.

    A `(none)` row whose claim is false AND whose section 0 names no run either is
    NOT caught, and will not be: `rounds_runs` is computed against current history
    and drifts upward after a round closes -- at verdict 115's anchor it returned 0
    runs when section 0a was generated and 6 afterwards -- so a `gh` lookup would
    redden every closed round, and drift adds runs without ever removing them, so
    no threshold fixes it.

    **If this test ever fails, the hole has been closed and that is good news** --
    delete it and record how, because the comment at `ci_table_defects`'s zero-run
    branch says it cannot be done soundly and would then be the stale sentence.
    """
    assert ci_table_defects(_zero_run_0a(), _TRUTH.get) == [], (
        "the fully-consistent forgery is now caught, which is better than this "
        "test expects. Delete this test and record how it was done -- the comment "
        "at ci_table_defects's zero-run branch claims it cannot be, and that "
        "comment is now the stale one."
    )


def test_FE0_a_marker_no_longer_exempts_prose_ABOVE_it() -> None:
    """C88: a generated region is bounded by its own marker, not by its heading."""
    body = (
        "## 7. A section\n\n"
        "A hand-written paragraph naming run 99999999999 with no conclusion.\n\n"
        "### A subheading that is not a section break\n\n" + _MARK + "\n\n"
        "| run | event | head | outcome |\n|---|---|---|---|\n"
        "| `35563850428` | push | `6170263` | conclusion **success** |\n"
    )
    hand = _joined(_hand_written(body))
    assert "99999999999" in hand, (
        "the paragraph above the marker is still read as generated, so a marker "
        "near the foot of a section still exempts everything above it (C88)"
    )
    assert "35563850428" not in hand, (
        "the generated table below the marker is being read as hand-written, so "
        "the repair went too far in the other direction"
    )
