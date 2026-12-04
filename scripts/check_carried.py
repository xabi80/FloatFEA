"""Every finding in the newest verdict appears in the newest report's `Carried`.

BS0. Twice in three rounds the report's `Carried` section dropped a whole
verdict's findings -- eleven items once, five of them blocking or STOP-class,
four untouched in the repository. Both times a review found it. `CLAUDE.md`
§ "Every claim carries its command" says the dependency list is part of what gets
re-read at every step, by a reader that was not the one who skipped it; this
makes that mechanical, so a report that does not carry every finding cannot end a
turn.

WHAT IT CHECKS AND WHAT IT DOES NOT. It compares the SET of `R<n>` identifiers
declared as findings in the newest verdict against the set mentioned anywhere in
the newest report's `Carried` section. It does not check that the status written
beside each one is true -- a report can carry `R142` and lie about it. That half
is the reviewer's, and this is the half a script can hold.

Exit status is 0 when every finding is carried, 1 otherwise. Usage:

    python scripts/check_carried.py [--verdict PATH] [--report PATH]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# A finding is declared as a bolded `**R<n>. (class)` heading in a verdict. The
# same file mentions many other `R<n>` in prose -- carried items, cross-
# references -- and those are not this verdict's findings.
# R1117: accepts a markdown heading as well as bold. See
# `scripts/carried_table.py` for the measurement and why six copies.
#
# AND THE DOT IS OPTIONAL (R1120). R1117's repair reached this anchor's
# PREFIX and left its SUFFIX requiring a dot immediately after the number --
# but the heading form the verdicts write puts the dot AFTER the
# parenthetical, `### R1106 (BLOCKS).`, so this reader stayed blind to every
# finding of the two newest verdicts while reporting `all 250 findings
# carried` and exiting 0. Half a repair that reports success is worse than
# none. Now identical to `carried_table.FINDING`.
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


def _read(path: Path) -> str:
    """Both files are hand-written markdown and are not reliably UTF-8.

    A verdict written with a Windows-1252 dash would make this script raise, and
    a guard that raises is a guard that gets removed. Decoded permissively: the
    only thing extracted is `R<n>`, which is ASCII in every encoding here.
    """
    return path.read_bytes().decode("utf-8", errors="replace")


def _closes(verdict: Path) -> str:
    """What the verdict file's ONE `Closes:` line says, or `""` (R1250's router, reader A).

    `docs/reviews/` is the one record the implementer cannot write, so this signal is
    unsettable by the constrained party and false mid-step, true at closure.

    **IT IS NOT "THE NEWEST VERDICT'S LINE", AND THAT IS WHAT THIS DOCSTRING USED TO SAY
    (R1297).** `re.search` takes the first match anywhere in the file, and the file
    accumulates newest-first (DX2) -- so the sentence is true only while the newest entry
    is the one carrying the line. It is FK1 that makes the reader unambiguous, not the
    ordering: "a closing verdict must use it, and no other verdict may carry the line", so
    at most one line exists and `re.search` finds THAT one wherever it sits.
    **It sits in an older entry right now**: R2 step 1's closing verdict carries it, and the
    EQ0 verdict of the closure commit was prepended above it carrying none. So the reader
    answers `R2/step-1` from an entry that is not the newest, which is correct -- the step
    IS closed -- and is not what the old wording described.
    `test_the_CLOSES_line_is_read_from_WHICHEVER_entry_carries_it` holds both readers to it.
    """
    found = re.search(r"^Closes:\s*(\S+)\s*$", _read(verdict), re.MULTILINE)
    return found.group(1) if found else ""


def _carrier(verdict: Path, report: Path) -> Path:
    """Where a closed step's `Carried` section lives, and where an open one's does.

    **R1250's REPAIR, APPLIED TO THE SECOND READER OF THE SAME PREDICATE.** The verdict
    that closes a step seals its report under EK3 -- "a closure commit NEVER touches a step
    report after that report's final verdict" -- so after closure the report CANNOT gain a
    row, and this script was asking for one. Measured at R2 step 0's closure: it demanded
    `R1243`, the step's only open blocking item, in a file no permitted edit could add it
    to. A guard whose only satisfying action is forbidden is not a guard anyone can answer.

    `tests/test_report_carried.py` reached the same wall from the other side (R1250) and
    the repair there was to resolve the artifact from the verdict's own `Closes:` line.
    This is that repair in the second place the predicate is implemented -- the FOURTH
    time in this step that one predicate with two readers needed fixing in both, after
    R1221's filter, R1240's scoping and the touched-line census.
    """
    closes = _closes(verdict)
    if not closes:
        return report
    # R1261, THE SIXTH INSTANCE: `tests/test_report_carried.py` checks that `Closes:`
    # names THIS milestone before routing -- `Closes: F7` closes another increment and
    # must not route -- and this reader did not. One predicate, two readers, diverging on
    # a second clause after they were made to agree on the first.
    #
    # **AND THE CLAUSE IS READ OFF THE SPLIT, NOT OFF THE STEP REGEX (R1265).** It used to
    # be `if m and m.group(1) != ...`, so the milestone was only checked for a value that
    # had already matched the STEP form -- which is why a bare `Closes: R2` fell past both
    # arms to the step report while `cz1_record` sent the same value to the artifact. This
    # function now has `cz1_record`'s own shape: milestone clause, then the step form, then
    # the milestone-level fallback that `_closure_path`'s docstring has described all
    # along -- "anything else falls back to `docs/closure/<MILESTONE>.md`, which is the
    # milestone-level convention and what every pre-R2 closure used".
    #
    # The consequence of the divergence was R1250's original defect one form over:
    # `check_carried` demanding rows in a file EK3 has sealed, which is a guard whose only
    # satisfying action is forbidden. Three of the five FK2 cases write a bare milestone,
    # so the majority of the suite's own routing cases sat in the cell this reader did not
    # implement. It failed LOUD -- exit 1 with a message, never a green -- which is why it
    # was a ledger row and not a block.
    #
    # Measured over THIRTEEN `Closes:` values against both readers, one variable each:
    # `agree 6 of 11` before and `agree 13 of 13` after. **This comment said "eleven ...
    # six before and ten after" and that was true for one edit (R1298)**: it was written
    # against the eleven-value grid, and the grid became thirteen when the arm below took
    # the eighth instance. BI3 and CP3 -- a figure whose rule moved underneath it, in a
    # comment rather than in a table.
    if closes.split("/", 1)[0] != _active_step()[0]:
        return report
    m = re.fullmatch(r"(\w+)/step-?(\d+)", closes.strip())
    if m:
        # R1256, SECOND READER. `if artifact.is_file(): return artifact` else the report
        # meant an ABSENT artifact fell back to the step report and the gate went green
        # about a file the closed step can no longer change. When `Closes:` names this
        # increment the artifact is OWED, so its absence is the absence of the record.
        return ROOT / "docs" / "closure" / f"{m.group(1)}-step{int(m.group(2))}.md"
    # **THE EIGHTH INSTANCE, FOUND BY EXTENDING THE GRID RATHER THAN RE-RUNNING IT.**
    # `Closes: R2/step-x` names this milestone in a step form the regex cannot read. With
    # the arm above alone, reader A sent it here to the step report and reader B sent it to
    # `docs/closure/R2.md`, so repairing R1265's cell would have left its neighbour
    # diverging -- `CLAUDE.md`: "half of an item is not the item". Falling through to the
    # milestone-level artifact is what the other reader does, so that is what this does.
    # It is not a value `scripts/write_verdict.py` can emit; it is the cell a malformed
    # hand-written line lands in, and a malformed line routing two ways is how the previous
    # seven instances each began.
    return ROOT / "docs" / "closure" / f"{closes.split('/', 1)[0]}.md"


def _newest_report_carried(report: Path) -> tuple[str, set[str]]:
    """The `Carried` section of the LAST revision in the report file."""
    text = _read(report)
    revisions = [m.start() for m in re.finditer(r"^# Revision \d+", text, re.MULTILINE)]
    body = text[revisions[-1] :] if revisions else text
    heads = [m for m in re.finditer(r"^##+ .*Carried.*$", body, re.MULTILINE)]
    if not heads:
        return body, set()
    start = heads[-1].end()
    nxt = re.search(r"^##+ ", body[start:], re.MULTILINE)
    section = body[start : start + nxt.start()] if nxt else body[start:]
    return section, set(_MENTION.findall(section))


def _active_step() -> tuple[str, int]:
    """`(milestone, step)` from whichever plan carries the step marker.

    **THE DEFAULTS BELOW WERE `docs/reviews/F2/step-4.md` AND
    `docs/reports/F2/step-4.md`, HARDCODED (EA2).** They named a milestone that
    closed and a step inside it, so every invocation without both flags checked
    whether F2 step 4's report carried F2 step 4's findings -- which it does, and
    always will. The answer was true and about nothing.

    This is the SIXTH site with the shape, and the fifth fix of it:
    `tests/test_report_carried.py` (DX2), `tests/test_plan_matches_tolerances.py`
    and `tests/test_report_guard_states.py` (C40, R601a), `scripts/ci_section.py`,
    `tests/test_report_numbers_are_sourced.py` (C60, R606), and this one. The
    resolver is duplicated rather than shared because a module for it would be new
    apparatus under DR1, and EA2 asks for no new helper module.

    Falls back to F2 step 4 rather than raising, so that a tree with no marker --
    between milestones -- fails the way it did before rather than crashing.
    """
    milestones = ROOT / "docs" / "milestones"
    # EVERY PLAN, NOT EVERY `F`-PLAN (FF0). The glob was `F*.md`, which was every
    # milestone this repository had ever had until R1, whose name does not start with
    # `F`. The marker grep is what identifies a plan, so widening the glob costs
    # nothing: a non-plan file here (`F2_figures.md`) carries no marker and is filtered
    # out by the same expression as before.
    #
    # **IT DID NOT FAIL LOUDLY, WHICH IS WHY IT IS FF0 AND NOT A CLOSURE ITEM.** With no
    # plan matching, this returns the F2 fall-back below, so every one of these four
    # resolvers would have gone on measuring F2's reports and reviews while R1 was the
    # milestone under execution -- a guard reporting green about the wrong milestone.
    carrying = [
        (plan, m)
        for plan in sorted(milestones.glob("*.md"))
        for m in [
            re.search(
                r"<!--\s*step-under-execution:\s*(\d+)\s*-->",
                plan.read_text(encoding="utf-8", errors="replace"),
            )
        ]
        if m
    ]
    if len(carrying) != 1:
        return "F2", 4
    plan, marker = carrying[0]
    return plan.stem, int(marker.group(1))


def main(argv: list[str] | None = None) -> int:
    milestone, step = _active_step()
    ap = argparse.ArgumentParser()
    ap.add_argument("--verdict", default=f"docs/reviews/{milestone}/step-{step}.md")
    ap.add_argument("--report", default=f"docs/reports/{milestone}/step-{step}.md")
    args = ap.parse_args(argv)

    verdict, report = ROOT / args.verdict, ROOT / args.report
    if not verdict.exists() or not report.exists():
        print(f"check_carried: {verdict} or {report} missing", file=sys.stderr)
        return 1

    findings = set(_FINDING.findall(_read(verdict)))
    if not findings:
        # A verdict with no findings parsed is a parse failure, not a clean bill.
        print(
            "check_carried: no findings parsed from the verdict -- the format "
            "changed and this check would pass on anything",
            file=sys.stderr,
        )
        return 1

    # R1250, second reader: after a step closes, EK3 seals its report and the closure
    # artifact is where the carried list lives. Open step -> the report, unchanged.
    carrier = _carrier(verdict, report)
    if carrier != report:
        if not carrier.is_file():
            # R1256: REFUSE, DO NOT RAISE. The first version of this repair let
            # `_read` hit `FileNotFoundError`, and this file's own docstring says why
            # that is not acceptable -- "a guard that raises is a guard that gets
            # removed". The absence of an owed artifact is a reportable state, and the
            # message has to say which file and why it is owed.
            print(
                f"check_carried: the newest verdict closes {_closes(verdict)}, so "
                f"{carrier.relative_to(ROOT).as_posix()} is OWED and does not exist. "
                "A closed step's Carried list lives in its closure artifact, because "
                "EK3 seals the report -- so there is nowhere left to read it from, and "
                "falling back to the report would report green about a file the closed "
                "step can no longer change.",
                file=sys.stderr,
            )
            return 1
        print(f"check_carried: the step is CLOSED, so reading {carrier.name}")
    section, carried = _newest_report_carried(carrier)
    if not section.strip():
        print("check_carried: the newest revision has no Carried section", file=sys.stderr)
        return 1

    missing = sorted(findings - carried, key=lambda r: int(r[1:]))
    if missing:
        print(
            "check_carried: the newest report's Carried section omits " f"{', '.join(missing)}",
            file=sys.stderr,
        )
        print(
            f"  verdict declares {len(findings)} findings; "
            f"{len(findings) - len(missing)} are carried",
            file=sys.stderr,
        )
        return 1

    print(f"check_carried: all {len(findings)} findings carried")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
