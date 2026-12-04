# FZ — standing rulings and escalation (reduce round trips)

*Recorded under FP0, verbatim, as the first commit of the turn that received it. Issued by
Xabier, 2026-10-31.*

## The directive, verbatim

```
DIRECTIVE FZ — standing rulings and escalation (reduce round trips)
Record: docs/directives/FZ.md, and link it from CLAUDE.md and
docs/SUPERVISOR.md so every session and the reviewer read it.

PURPOSE: decide covered questions yourself under the rulings below. Do not
stop to ask. Record each self-ruling in the active directive record as
"SR-<n>: question / ruling applied (FZ rule #) / why", then continue.

STANDING RULINGS (apply without asking)
 1. Blocking: FR1 only. A silently wrong published result blocks;
    everything else goes in the ledger, and is fixed in-cycle if cheap.
 2. Inputs: refuse rather than silently adjust. An exact, documented
    equivalence (e.g. 360 ≡ 0) is accepted on both the recorded and the
    declared side, so the two are never asymmetric.
 3. Every new numeric comparison gets a named tolerance in tolerances.py,
    with its justification and a counter-test showing a just-outside
    value is refused. Never widen an existing tolerance.
 4. Physics found wrong in the UNCONSERVATIVE direction: fix it, mark the
    affected published tables/figures SUPERSEDED with a dated note, give
    an old/new ratio table, and report it in the digest. Do not wait for
    approval. CONSERVATIVE-direction errors: ledger, fix if cheap.
 5. Self-found defects: fix, and add a named test row so they can't
    regress. No ruling needed.
 6. Provenance: derived or stand-in values are marked in human-readable
    outputs (report.md, user guide), never by adding keys to
    machine-readable outputs.
 7. Ambiguous directive wording: take the reading consistent with
    existing conventions and tests, record it as an SR, continue. If both
    readings give the same published numbers, pick the simpler one.
 8. Scope: never trim R1. Work outside R1 → ledger for R2.

ESCALATE (stop that item, keep working on others) ONLY for:
 a. Any change to FloatSim/HSP-stable, or running platform_bem.py.
 b. New physical inputs or design assumptions (masses, truss depth,
    materials, geometry).
 c. Changes to the code-check basis (API RP 2A parameters, Fy, K, C_m,
    allowable increases).
 d. Anything requiring a standing constraint to be broken (tolerance
    widened, test skipped/xfailed, force-push, hook bypass, writing to
    docs/reviews/ outside write_verdict.py).
 e. A forecast that R1 slips past 10 Nov.
 f. Two defensible readings that give DIFFERENT published numbers, where
    no convention or test picks one.

DIGEST (replaces per-item reports to the supervisor)
  Once per working day, or at each step completion if sooner, write
  docs/digests/<date>.md and print it. Contents:
    - done (commits, CI state)
    - SRs taken (one line each)
    - superseded published results (rule 4)
    - escalations (a–f), each with your recommended option first
    - next
  Keep it under one screen. Escalations are the only part needing a reply.

Continue the current queue under FZ: FY1/FY2/FY5 test rows and
docstring, golden check, FY3, the step-3 report revision 1, then FL3.
```

## What FZ changes about how this repository is worked

**It replaces asking with deciding, for everything its eight rulings cover**, and it
replaces the per-item report to the supervisor with a once-a-day digest. What it does not
change is the gate: `CLAUDE.md`'s step gating, the reviewer's verdicts and the ES0 revision
cap are untouched, and FZ (d) makes breaking any standing constraint an escalation rather
than a self-ruling.

**The three questions this session had already stopped to ask would now be decided, not
asked** — and recording that is the honest measure of what FZ costs and buys:

* **FX** (the Carried-table generator blocked by a hook) would still be an escalation,
  under FZ (d): a hook bypass is named there explicitly. Asking was right.
* **FY1's `[0, 360)`** would be decided under rule 2's second sentence, which settles the
  recorded/declared asymmetry directly — and would have reached FY5.1's answer without a
  round trip.
* **FY2's derived-height disclosure**, which the FY1/FY2 work named and declined to build,
  is rule 6 exactly: marked in `report.md`, never by a key in a machine-readable output.
  That is FY5.2's answer, reached without asking.

So two of the three round trips this cycle spent were avoidable under FZ and one was not.

## Where self-rulings are recorded, and the first one

FZ says "the active directive record". **This file is that record for FZ-era rulings**, in
a running log below, rather than each SR going into whichever directive file happens to be
newest. The reading and the reason are themselves SR-1.

### SR log

**SR-1: where does an SR get written?**
*Ruling applied:* FZ rule 7 (ambiguous wording → the reading consistent with existing
conventions, recorded as an SR).
*Why:* "the active directive record" has two readings — this file, or the newest directive
file at the time of each ruling. The second scatters a running log across `FY.md`, `FZ.md`
and every later file, so a reader looking for "what did this session decide on its own"
would have to know the directive sequence first. `docs/directives/README.md` is already the
index of the record and points at one file per directive; one SR log in the file that
created the mechanism is the reading consistent with that. No published number depends on
either reading, so rule 7's tie-break — pick the simpler one — also selects this.

**SR-2: what is "per grid cell" for FY3's old/new ratio table, when the shipped example has
`truss_sizing` OFF and its `(h, b)` grid commented out?**
*Ruling applied:* FZ rule 7 (ambiguous wording → the reading consistent with existing
conventions and tests).
*Why:* two readings. (i) A probe load at a configuration where the inclined face governs,
which is what verdict 42 used to show the defect reaches the published column. (ii) The
example's own declared grid — `depths × widths × shapes` from the commented `truss:` block
— at the deck's own governing rows. **Taken: (ii).** FY3's phrase is "per grid cell" and
`truss_sizing.md` is published over that grid, so "cell" already denotes a row of that
table; a probe load would produce a table of a configuration no deliverable contains. The
probe is kept as well, as the absolute `h = 2, b = 8` cell FY3 separately requires, because
it is the configuration where the whole factor lands in the published column and the grid's
own rows mask it. Both readings are reported; neither replaces the other.

**SR-3: the triangle's torsion closure — against Bredt's identity, or against the module's
own wall forces?**
*Ruling applied:* FZ rule 1 (what blocks is a silently wrong published result) with rule 5
(self-found defects fixed, not ruled on).
*Why:* my first closure measurement computed the triangle's recovered `Mx/T` as
`2 · A_enc · q`, which is Bredt's identity and therefore `1.000000` whatever the module
does — a check that cannot fail, which is the R434 shape this repository has a guard for.
It was replaced before anything was claimed from it: the closure now sums the moments of
the module's OWN wall magnitudes about a point, with each wall's real lever, so a wrong
magnitude moves the answer. Worst `|closure − 1|` over the declared grid is `2.22e-16` on
`Vz` and exactly `0` on `Mx/T`. No ruling was needed on the physics; what needed recording
is that the first version of the evidence was vacuous and why.

**SR-4: does FY3's "mark the triangle tables SUPERSEDED" mean recompute them?**
*Ruling applied:* FZ rule 7 (ambiguous wording -> the reading consistent with existing
conventions), with rule 4 (unconservative physics: fix, mark SUPERSEDED, give a ratio table).
*Why:* two readings. (i) Fix `scripts/measure/f6b_truss_sizing.py` as well and regenerate
F6b's numbers. (ii) Leave the numbers as the record of what F6b published and mark them,
pointing at the corrected values. **Taken: (ii).** FY3's own words are "mark ... SUPERSEDED
with a dated note pointing to the corrected values" -- under (i) there would be nothing to
point at, and "superseded" would be the wrong word for a document that now agrees.
Recomputing would also destroy the evidence that the correction was needed, which is what
rule 4's ratio table exists to keep readable. The note carries no measured figure, because
that document's standing rule is that none is typed into it; it names which column moves
least and which most, and points at R1's `truss_sizing.md` and the step report.

**SR-5: the F6b generator wrote the deliverable and then exited 1.**
*Ruling applied:* FZ rule 1 (not blocking under FR1, fixed in-cycle because cheap) with
rule 5 (self-found defect: fix and add a named row).
*Why:* `args.out.relative_to(ROOT)` on the final log line raises `ValueError` for any
`--out` not under the repository root. The write had already happened, so the artifact was
on disk at 17516 bytes and the process exited 1 -- a caller checking the exit code concludes
the file was not produced; one that does not gets a traceback beside a correct artifact. No
number is wrong, so FR1 does not make it blocking; it is one line, so it is fixed now rather
than ledgered. **And it had already cost something before it was found:** my first
verification of the supersession printed "REGENERATES BYTE-IDENTICAL" from a `cmp` of two
files written by crashed runs, because a `&&` chain hides a non-zero exit whenever the next
command succeeds on the wreckage. That claim was withdrawn and re-measured with exit codes
checked.

**SR-6: FY2's derived height was computed from a lambda nothing had reconciled.**
*Ruling applied:* FZ rule 1 (FR1: a silently wrong published number blocks, so it is fixed
ahead of everything else) with rule 5 (self-found defect: fix and add a named row) and
EH4 (the boundary solved in both directions, including the two that weaken the check).
*Why:* FY2 made `_resolve_height_pair` derive the missing height from `run.lambda`. The
sidecar's `run.lambda` and the npz's `froude_lambda` are two records of ONE fact, and the
comparison between them lived inside `validated_export_scale` -- the door a deliverable
resolves its SCALE through, not the door `run()` resolves the BASIS through.
`exported_wave_basis` went straight to `wave_basis_from_sidecar`. Measured on the shipped
pair with `run.lambda` edited to 25.0 against an npz key of 50.0:

    model 0.484 only  ->  full published as 12.1 m    EXIT 0   (24.2 m is the truth)
    full 24.2 only    ->  model published as 0.968 m  EXIT 0   (0.484 m is the truth)

Wrong by exactly the ratio of the two records, in `report.md` and in both CSV headers, and
in the breaking band: at `governing_periods: [12.5]` the same recorded period came out
`too short for this height` at 24.2 m and `too long for this height` at 12.1 m, both at
exit 0. That is the sentence FR1 asks for -- a wrong number and a wrong verdict in a
published deliverable, with nothing saying so.

**AND MY FIRST ACCOUNT OF IT WAS TOO NARROW, WHICH IS WORTH RECORDING BECAUSE THE
CORRECTION WIDENED THE DEFECT.** I wrote -- in the commit message and in the docstring --
that the pair check already refused a lambda disagreement whenever both heights were
recorded. That holds for one of the two ways both heights can be recorded. A sidecar
belonging to a DIFFERENT export carries heights consistent with its OWN lambda, and then
`0.968 * 25 == 24.2` exactly, so FY2's check has nothing to complain about and `25.0` is
inside `FROUDE_LAMBDA`. Driven through the basis door alone: **ACCEPTED**, publishing
`lambda = 25.0` and `wave_height_model_m = 0.968` where `24.2/50 = 0.484` is the truth. A
published scale and a published model height, each wrong by the ratio of the two records,
with every check that existed green. Three shapes; that one fired nothing, and it is the
one a real mismatched pair would have.

**It was found by a red test whose outcome was right.** `test_R933_a_DISAGREEING_scale_is
_refused_by_both` refused the disagreeing pair with a message naming the two HEIGHTS,
which at that input are the two numbers that are correct; the record that is wrong is the
lambda. Exit code and "wrote nothing" were both right, and only the assertion on the
message saw it. Under FR1 that half is a ledger item, not a block -- the derivation half
is the block.

*The repair:* the comparison is extracted to `refuse_separated_scale_records`, one
decision at one site, called by `validated_export_scale` as before AND by
`exported_wave_basis` before it resolves a basis against the sidecar's lambda. Both
generators resolve the scale before the basis, so their refusal names the record that has
to be repaired. `pipeline.py` had itself described that call order as a thing that
"happens to" hold; that comment is now a stated dependency, and the regression cell that
went red is what holds it.

**SR-7: `np.load`'s exception handler was marked `# pragma: no cover` and was wrong for
three of six malformed npz shapes.**
*Ruling applied:* FZ rule 1 (ledger under FR1 -- no number is wrong, the run dies with a
traceback instead of a named refusal) with rule 5 (self-found defect: fix in-cycle, add a
named row).
*Why:* `exported_froude_lambda` caught `(OSError, ValueError)` behind
`# pragma: no cover - unreadable npz`. Measured:

    empty file       EOFError            NOT caught -- derives straight from Exception
    text file        ValueError          caught
    truncated npz    zipfile.BadZipFile  NOT caught -- derives straight from Exception
    a directory      PermissionError     caught (OSError)
    missing          FileNotFoundError   caught (OSError)
    zip magic only   zipfile.BadZipFile  NOT caught

So `floatfea run` on an empty or truncated npz gave an uncaught traceback where the code's
own intent is the named refusal "the npz could not be read". **A `# pragma: no cover` on an
exception handler is a statement that nothing ever measured it**, and this one was wrong
for half the shapes it names.

**It was found because I copied it.** `_npz_scale_key`, written for SR-6's repair, took
that handler verbatim and inherited the hole; `test_R877_the_READER_ITSELF_validates_not
_only_the_helper` -- which writes its npz as `b""` on purpose -- went red with `EOFError`
raised out of my new function. The repair is one shared `UNREADABLE_NPZ` tuple rather than
a second corrected copy, which is R983's rule and is exactly what the copy demonstrated.
Six shapes, six rows, in
`test_SR6_every_UNREADABLE_npz_shape_reaches_the_NAMED_refusal`.

**SR-8: the same defect one file type over -- `(OSError, json.JSONDecodeError)` at four
sites, none of them catching `UnicodeDecodeError`.**
*Ruling applied:* FZ rule 1 (ledger under FR1 -- no number is wrong; the run dies with a
traceback where a named refusal is intended) with rule 5 (self-found: fix in-cycle, named
row).
*Why:* a provenance sidecar that exists and is not UTF-8 raises out of
`read_text(encoding="utf-8")`, before `json.loads` is reached. `UnicodeDecodeError` is a
`ValueError` subclass and `json.JSONDecodeError` is a *different* `ValueError` subclass,
so naming the second does not catch the first. Measured: both
`refuse_separated_scale_records` and `wave_basis_from_sidecar` raised
`UnicodeDecodeError` on `b"\xff\xfe\x00binary garbage not utf8"`.

The site that matters is `wave_basis_from_sidecar`, whose refusal text is *"exists and
cannot be read as JSON"* -- exactly this case, bypassed. **R1007's distinction is what
this protects**: an UNREADABLE sidecar is not an ABSENT one, and a traceback is not that
distinction either; it is the third outcome, where the run dies without naming the file.

*Why it is in this commit and not ledgered, stated so the gate can rule on the
judgement rather than infer it:* **it was found by asking SR-7's question at the next
reader**, and the census is over `json.JSONDecodeError` in the whole module rather than
over the two sites this repair happened to touch -- four found, four fixed, one shared
`UNREADABLE_JSON`. Having just fixed one instance of "a handler that names two classes
and misses a third", leaving three known instances of it standing is the narrow-census
failure FR1 lists as a non-blocking class and which has cost this milestone three rounds
elsewhere. If the reviewer rules it scope creep in an FF0 commit, the repair is sound and
only its placement is wrong.

**And SR-7 had a second half, in code this commit WROTE.** `_npz_scale_key` kept the
`np.load` inside the handler and the conversion after it, so
`np.asarray(recorded).reshape(()).item()` sat outside. `is_recorded_number` is **True**
for a multi-element array, so `froude_lambda = np.array([50.0, 25.0])` raised
`ValueError` as a bare traceback out of `exported_wave_basis` -- while
`exported_froude_lambda`, which has the identical conversion INSIDE its own `try`,
answered `the npz could not be read (cannot reshape array of size 2 into shape ())`. Two
readers, one input, one crash and one named reason. Three shapes measured (two elements,
empty array, 2x2); all three behaved that way, and all three are rows in
`test_SR7_a_MULTI_ELEMENT_scale_key_reaches_the_NAMED_refusal`.

**SR-9: the refusal message computed a ratio, which divided by zero on one input and
published nonsense on another. A defect this commit INTRODUCED.**
*Ruling applied:* FZ rule 5 (self-found: fix in-cycle, named row). Under FR1 a crash is
not a wrong number, so it does not block -- but it is mine and it is one line.
*Why:* the message read `wrong by {ratio}x` with
`ratio = max(key, beside) / min(key, beside)`. `is_recorded_number(0.0)` is **True**, and
`exported_wave_basis` reaches this comparison BEFORE any domain check --
`validated_export_scale` range-checks against `FROUDE_LAMBDA`, but that is the other
door. Driven through `exported_wave_basis` with the npz key at 50.0:

    run.lambda = 0.0     ZeroDivisionError: float division by zero
    run.lambda = -50.0   refused, and its own text read `wrong by -1x`
    run.lambda = 25.0    refused, `wrong by 2x`   <- the only case I had checked

So: a crash on the main `run()` path, and a nonsense figure inside a refusal, from a
quotient that existed only to decorate a message.

*The repair is removal, not a guard.* The message already states both recorded values,
so the quotient is the reader's to take, and a division that crashes on one input and
lies on another is not worth keeping for prose. **A decorative figure is still a
figure**, and this one was measured at exactly one input -- the same shape as EU1's
lesson about a constant that is right at the configuration its author chose.

*How it was found, because that is the transferable part:* not by a test and not by
review, but by reading my own diff with the comments stripped and asking what every
computed expression does at its boundaries. `ratio` was the only arithmetic in the
function. Three rows pin it, including `-0.0`, where the sign is invisible in the text
and the division would still have failed.

**SR-10: the F6b sizing generator wrote both deliverables and then exited 1.**
*Ruling applied:* FZ rule 1 (not blocking under FR1) with rule 5 (self-found defect:
fix and add a named row).
*Why:* recorded here because SR-1 rules that this file is the record and SR-10 reached
only `docs/digests/2026-11-02.md`. It is SR-5's defect in a second generator:
`args.out.relative_to(ROOT)` on the closing log line raises `ValueError` for any `--out`
outside the repository root, after both the CSV and the JSON are on disk. A caller
reading the exit code concludes nothing was produced. The repair is a `_shown()` helper
that falls back to the absolute path, and
`test_SR10_the_SIZING_generator_also_does_not_crash_AFTER_writing`. **Four sites still
carry the bare form** under `scripts/measure/` — `api_wsd_utilisation.py`,
`f6a_premise_check.py`, `f6a_report.py`, `f6a_required_section.py` — recorded at
`member_forces_table.py:486` before I found this one, so the family is a known deferral
and not a discovery of mine.

**SR-11: 1905 report-guard reds whose test ids each name a site of the newest verdict —
boundary reds under FS1's first limb, or CZ1 (iv)?**
*Ruling applied:* FZ rule 7 (ambiguous wording → the reading consistent with existing
conventions), with rule 5 (self-found defect: fixed, named row).
*Why:* two readings, and the literal one is wrong. FS1's predicate is "every red names a
finding or a site of the newest verdict". All 1905 ids of
`test_every_named_site_is_touched_or_declared` do exactly that, so read as a pattern
match on the id, every one is waived. **Taken: they are not boundary reds.** EG3 names
two states and both are self-clearing — state (1) is cleared by the verdict, state (2)
**by the answering report and not by time**, which is the eighty-third verdict's own
sharpening. Here the verdict exists *and* the answering report exists, so neither state
obtains; a red that survives both is not at a boundary, it is a defect in the report.
And it was: the revision omitted the generated declaration block entirely. Step 2's own
report carries **367** `no change` lines; the draft of this one carried **0**.

The reading matters beyond this instance, so it is stated as a rule rather than as an
outcome: **FS1's limbs are tests of the CAUSE of a red, not patterns over its id.** A
waiver read as a pattern over ids would have passed 1905 unanswered sites into a
reviewed revision, which is the `R29` shape — half of an item is not the item — at a
scale no reviewer could be expected to notice by reading.

*The repair:* `python scripts/untouched_sites.py` generates §8b, and the reason column
is keyed on the same pointer file §8's table is generated from. All 1905 rows fall in
one class, `later`, because the diff reaches every site of `R1106`, `R1107` and `R1108`
and every other row belongs to a finding §7 carries unswept.

**SR-12: `test_the_CI_TABLE_agrees_with_gh_FOR_EVERY_ROW` is one of the two tests FT1's
limb two exists for. It was red. Is it waived?**
*Ruling applied:* FZ rule 7, and `CLAUDE.md`'s own sentence that both limbs are reasons
and neither is a list of names.
*Why:* **no.** FT1 names that test because *no run exists for a commit before it is
pushed* — that is the reason, and the two names are illustrations of it. This red had a
different cause: the revision carried no `## 0a` table at all, because the assembler ran
`scripts/ci_section.py` and never `--rounds`. A waiver claimed on the name would have
hidden a missing generated section behind a rule written for a missing CI run.

This is the same error as SR-11 in the opposite direction — there a red was waived by
matching an id, here one would be waived by matching a name — and it is why the
enumerated lists went in the first place. **A red is ruled on by its cause.** With §0a
present the test passes, which is the control: one variable moved.

**SR-13: a published figure of mine was stale by eleven lines.**
*Ruling applied:* FZ rule 5 (self-found defect: fixed, stated rather than quietly
corrected).
*Why:* §7 cited `NODE_COINCIDENCE_DECIMALS` at `floatfea/tolerances.py:1793`. That was
the line when I measured it; `325fd2e` then added eleven lines above the declaration and
the line became **1804**. Nothing re-takes a measurement when the file beneath it moves.
**This is the fourth figure of mine in two days voided by the same ordering**, which is
what CP3 exists for — the paste is the LAST edit — and the fourth instance is the reason
it is recorded as a ruling rather than as a typo. The report states the correction in the
`judge` field of the triple that carries the new figure, so a reader who remembers `1793`
is told what happened to it.

**SR-14: the reviewer and I both allocated `R1117`, to different findings.**
*Ruling applied:* FZ rule 7 (ambiguous wording → the reading consistent with existing
conventions), with rule 5.
*Why:* I took `R1117` for the finding-anchor defect, found while building the Carried
table, at a moment when the verdict file's highest id was `R1116`. The reviewer
concurrently took `R1117` for a finding against itself in the addendum `6f14aba` — it
removed its own worktree while a two-hour measurement was still reading it, and 33 of
that run's reds were that. **Taken: the reviewer's allocation is canonical and mine
moves to `R1118`.** `docs/reviews/` is written only by `scripts/write_verdict.py` and
the implementer never writes a verdict, so the ledger's numbering is the reviewer's to
allocate; there is no competing convention and nothing to escalate under rule 6.

It is not a cosmetic clash. `scripts/carried_table.py` generates a row for `R1117` from
the verdict, and the report's §5 was titled `R1117`: **a carried row resolving to a
section about a different finding is a wrong pointer in a published deliverable**, which
is what FR1's first head covers. The report now carries `R1118` in §5 and the addendum's
`R1117` in §5a.

**What cannot be corrected is three commit messages** — `31bae09`, `3861fa0` and
`64af726` — which call the anchor defect `R1117`. History here is linear and force-push
is forbidden. §5a is the record, and it says which of the log's four `R1117` hits is
whose, because a reader grepping the log would otherwise find a contradiction with no
resolution in the repository.

**SR-15: the first commit of revision 1 answered the wrong verdict, and every generated
section inherited it.**
*Ruling applied:* FZ rule 5 (self-found defect: fixed, named test row).
*Why:* the `Answers:` line named `ea92019`, verdict 43. The addendum `6f14aba` is a
newer verdict entry, written after `3861fa0` published revision 1. Every generated
section anchors on that sha — `scripts/ci_section.py` walks `Answers:` → the verdict's
own header → the judged commit — so §0, §0a, §8 and §8b were all produced against the
verdict file **as it stood before the addendum existed**. The repair is one line of
header and a full regeneration, not an edit.

**The reusable half, and it is the second instance in this step:** a generator given a
stale anchor does not fail. It succeeds, against the wrong input, and emits a complete
and plausible section. The first instance was anchoring on `a2c3f5c` earlier in this
step, which produced a §0 about verdict 42 that read perfectly. Neither was caught by
reading; both were caught by `test_the_answered_verdict_is_the_NEWEST_one`, which fired
only once the report commit existed — CZ1's reusable half, since the comparison is
between the report's commit and the verdict's.

**SR-16: BP0 asked for §0a's figure in the repair commit, and it moved one commit later. ITS STATED REASON WAS REFUTED BY VERDICT 46 (R1136) — see the correction below; the ruling stands and the reason does not.**
*Ruling applied:* FZ rule 1 (what blocks: FR1 only) and FZ rule 7 (ambiguous wording
resolved toward existing conventions).
*Why:* verdict 45's closing condition for R1119 says "section 0a's figure for `64af726`
is regenerated in the same commit, because BP0 says a figure whose rule moved is
regenerated or withdrawn". Touching the report at all, without also writing revision 2's
`Answers:` header, makes `test_the_answered_verdict_is_the_NEWEST_one` red — measured in
a worktree of my own at `903f38b` by appending one comment line and committing: `1 failed,
2637 deselected`, "the report at `e1e3c6d` is newer than the verdict at `903f38b` and
names `6f14aba`". That red names no finding and no site of the newest verdict and its
subject is not its own commit, so under FS1/FT1 it **blocks**, and no revision existed yet
that could clear it. So the figure moved one commit later, the repair commit's own message
said it was known wrong in between and why, and revision 2 carries it.

**The reusable half, as originally written:** "in the same commit" is a reasonable
instruction that two other rules make impossible to obey here. Resolving it toward the
convention — a report revision is a unit, and a figure inside one moves with its header —
was the only reading that did not ship a blocking red to buy a correct figure one commit
earlier.

**CORRECTION, R1136 (verdict 46). The paragraph above is wrong and it is left standing so
that is visible.** Verdict 46 ruled BP0 **satisfied** at the judged commit and declined to
make the one-commit lag a finding — the figure is script-regenerated where the run belongs
and the commit in between says in its own message that it was wrong, which is the opposite
of the failure BP0 exists for. What it found instead is that *the reason was never
established*:

    cmd   at `fcfb770`: §0a's 1915 corrected AND a revision-2
          `Answers: verdict 45 @ 903f38b` header opened, in the SAME commit
    out   test_the_answered_verdict_is_the_NEWEST_one   1 passed
    cell  one variable against my own arm: the header is present

My cell appended a comment line to the report **without** the header and showed the guard
red. That is a true measurement and the conclusion drawn from it does not follow: showing
that A alone is red does not show that A and B cannot be done together. **The two rules did
not make the instruction impossible to obey; I did not test the configuration the
instruction implied.** That is EU1's lesson in a round with no tolerance in it — the
adversarial case is the one nobody chose — and it is the second time in this step that a
cell of mine measured one arm and a sentence of mine claimed both.

What survives: the figure moved one commit later, the commit in between disclosed it, and
BP0 is satisfied. What does not: "it could not go there".

**SR-17: a seventh copy of the finding anchor, ruled blocking-class and repaired at once.**
*Ruling applied:* FZ rule 5 (self-found defect: fixed, named test row) and FZ rule 1.
*Why:* `tests/test_report_carried.py:3411` at `cd6d6fe` was `^\*\*(R\d+)[.\s]` — bold
only — in a function no enumeration of the six copies ever named. Measured: the shipped
anchor saw **250** distinct findings and **none** of R1106 and above; `_FINDING` sees
**269** including all nineteen heading-form findings. So `SITES` was empty for every
finding of verdicts 43, 44 and 45, `test_every_named_site_is_touched_or_declared` passed
vacuously for all of them, and revision 1's published §8b — headed "every site the verdict
names that this diff does not touch" — contained **1938 rows and not one site of the
verdict it answered**. Repaired by using the module's own constant: seven copies become
six and R983's ledger row becomes true as written. Not ledgered, because a published
section with a wrong row set and a gate that cannot fire are FR1's first head.

**The reusable half, and it is why this was not found by reading:** R1118 and R1120 were
both found by reading a regex, and this survived both readings. It was found by asking why
a generated table had 1938 rows and none of them belonged to the verdict in its own
heading — a row count taken as a measurement instead of as a question.

**SR-18: the collected-set golden was 944 names stale, and that is not blocking.**
*Ruling applied:* FZ rule 1 (what blocks: FR1 only).
*Why:* `tests/goldens/collected_tests.txt` protected **685** test functions of **1629**;
`tests/regression` was protecting 9 of 192 and `tests/unit` 73 of 253. The guard is
one-directional, so everything it did carry was still checked and nothing it reported was
false — no wrong number anywhere and no input used other than as declared, so it cannot
produce a silently wrong result. What it meant is that 944 test functions could have been
deleted with nothing in the repository saying so. Regenerated in its own commit, where the
addition-only property is readable: 949 insertions, 5 deletions, **all five of them
`[root] N` count headers and none a test name**.

**SR-19: §8b's reason column gained a fourth class rather than reusing `later`.**
*Ruling applied:* FZ rule 7 (ambiguous wording resolved toward existing conventions).
*Why:* R1106, R1107, R1108 and R1117 are **closed** by verdict 45, not carried unswept, so
their untouched sites could not honestly read "carried by name in §7, unswept (ES0)". A
`carried` class was added to the three the fill script already had, keyed on the same
pointer file §8's table is generated from so a site's disposition and its finding's cannot
disagree. 25 rows take it. The alternative — calling a closed item `later` — is the kind of
sentence a reader would take at face value.

**SR-20: revision 1's §0a was regenerated IN PLACE rather than withdrawn.**
*Ruling applied:* FZ rule 6 (derived values marked in human-readable outputs only) and
FZ rule 7.
*Why:* BP0 allows "regenerated or withdrawn". Revision 2's own §0a is anchored on
`cd6d6fe` and mentions the run whose figure was wrong **0 times**, so the corrected figure
had nowhere else to go. §0 was left untouched and that is a measurement, not a choice:
regenerating it gave **1912 lines against 1912, 0 changed**, which is verdict 45's closing
condition (iii) — the `a2c3f5c` run still yields exactly 1893 — confirmed through the
generator rather than through the regex. §0a changed by **five lines**: the figure, the two
ids the old reader could not name, and one table row for a run that did not exist when
revision 1 was committed.

**SR-21: R1128 closed by WIDENING the gate, not by narrowing the heading.**
*Ruling applied:* FZ rule 1 (what blocks: FR1 only) and FZ rule 3 (unconservative
physics — here, an unconservative GATE — is fixed rather than documented around).
*Why:* verdict 46 offered both and called them equally acceptable, refusing only "the
universal heading over the narrow set". Narrowing would have left the gate structurally
unable to see a site in a published deliverable — `results/F6b/truss_sizing.csv`,
`docs/F4_member_forces.csv`, `docs/F6_utilisation.csv` — which is the EZ0 class CZ0 was
amended to protect and the most important kind of site there is. The two copies of the
decision already disagreed by `yml`, so there was no designed domain to preserve, and the
pattern's own comment cites C119/R641 as a parser repair under EK2. **And the list was
derived rather than taken:** path-shaped tokens with ANY extension are dominated by
non-files (`cd6d6fe..HEAD` 416 times, plus hundreds of attribute accesses), so an
enumerated class is the design and extending the enumeration is the repair. Each of the
six added names a real path.

**SR-22: the eleven closure items were fixed in revision 3 rather than deferred to the
closure commit.**
*Ruling applied:* FZ rule 5 (self-found defect: fixed with a named test row) read
together with CZ0's closure-item rule.
*Why:* CZ0 says a closure item is fixed once in the closure commit and not re-reviewed
item by item. **Revision 3 is the last revision ES0 allows**, so there is no later
reviewed round, and several of the eleven are wrong published figures in sections this
revision regenerates anyway — a stale `1915`, a needle whose `out` describes a different
set, a count that does not match its list, and a section claiming a repair that was not
there. Leaving a sentence I know to be false inside a section I am rewriting is worse than
the round it would cost, and the closure artifact will carry the list regardless.

**SR-23: R1134 closed by MARKING the figure's commit rather than re-taking it.**
*Ruling applied:* FZ rule 6 (derived values marked in human-readable outputs only) and
FZ rule 7.
*Why:* the condition allowed either. Revision 1's §10 is prose about what revision 1
measured; re-taking the number inside a closed revision's prose would make the report say
revision 1 had seen a figure it had not. Revision 1's §0a was regenerated because it is a
GENERATED section whose rule moved — BP0's actual subject — and §10 is not.

**SR-24: R1135 closed WITHOUT adding an id-shaped requirement to the reader.**
*Ruling applied:* FZ rule 7 (ambiguous wording resolved toward existing conventions).
*Why:* the condition allowed "or the reader requires the name to look like an id".
Requiring a double colon would be a second predicate on a reader whose live domain is
measured clean at 0 of 3810 real names, and this step has already produced three findings
of the form "a narrower predicate opened a hole the looser one covered". The sentence is
reduced to the shapes measured instead, and names what it does not check.

**SR-25: R1139 closed by branch (i) — the pattern admits a stemless dotfile.**
*Ruling applied:* FZ rule 1 (what blocks: FR1 only) and FZ rule 3 (an unconservative gate
is fixed, not documented around).
*Why:* verdict 47 offered two branches and called both acceptable, refusing only the
universal heading over the narrow set. Declaring the narrow domain would have left the gate
structurally unable to see `.gitattributes` — named in R959, R967 and R975, which are the
findings about the BYTE CONTENT of published CSV deliverables, and `.gitattributes` is what
decides those bytes. Same reasoning as SR-21 one shape over. **Measured in both
directions:** the dotfile branch gains EXACTLY the three rows R1139 names and loses
nothing; `./.git`, `.github`, `.gitattributes-backup`, `.gitattributesX` and
`x.gitattributes` are all refused; the four R507 controls hold and `frames.txt` stays out.
**And R1128's widening route is dead for this shape** — adding `gitattributes` to the
extension class gains 0 rows, because `[\w.-]+\.` needs a character before the dot. The
reviewer measured that too, independently.

**SR-25's FIGURE IS CORRECTED: THE DELTA IS FOUR ROWS, NOT THREE.** Left standing with the
correction beneath it, as SR-16 and SR-28 are. *Corrected 3 November, at step 4's first
commit.* The sentence "gains EXACTLY the three rows R1139 names" was correct when taken and
describes a tree that has moved: **`SITES` is derived from the NEWEST verdict file**, the
patch was measured while verdict 46 was newest, and verdict 47's own R1139 block names
`.gitattributes` in its text. So the set is `('R959', …)`, `('R967', …)`, `('R975', …)` **and
`('R1139', '.gitattributes', 0)`**. This is BP0 — when the rule beneath a figure moves, the
figure is regenerated or withdrawn in the same commit — and the rule that moved is which
verdict is newest. **A repair whose row count depends on which verdict is newest is not a
fixed delta**, which is the reusable half: the same holds for verdict 47's own `2167 of
2170`, correct against verdict 46 and stale the moment 47 existed. Both directions were
re-measured at the shipped tree: the branch gains SIX rows over THREE paths —
`.gitattributes`, `.gitignore` and `.gitkeep`, measured at verdict 48's own judged commit
`66c7331`, where the two extra paths come from verdict 47's R1139 block naming them in its
own text (R1147). The count is a function of WHICH VERDICT FILE IS NEWEST and has now read
three, then four, then six, then eleven for that reason — so it is cited here with the
commit it was taken at rather than as a property of the branch. The five refused shapes
and `frames.txt` are unchanged.

**SR-26: `_is_a_site` is NARROWED for stemless dotfiles, and the cost is stated.**
*Ruling applied:* FZ rule 5 (self-found defect: fixed, with the measurement named).
*Why:* the first form of the repair gained FOUR rows, not three. The fourth was
`('R1122', './.git', 0)` — a fragment of `find . -not -path "./.git/*"` inside R1122's
block, which is a directory in a shell exclusion and not a site at all. It got in because
R518 admits any separator-bearing path even when nothing is there, on the ground that a
closing condition may name a file to be CREATED. **That ground rests on the extension
telling a filename from a directory name, and a stemless dotfile has no extension.** So a
stemless dotfile must now be tracked, separator or not.

**What the narrowing costs, said rather than left to be found:** a stemless dotfile a
closing condition asks to be created is not a site until it exists. That is the one
direction R518 says must never be silent, so it is said here, in the docstring, and in the
report. The extension form is UNCHANGED —
`tests/verification/rung1/test_new_thing.py` is still a site before it exists — and the
narrowing reaches only the shape that produced the noise. **This is the third time in two
steps that a narrower predicate opened something; it is recorded as a cost rather than
presented as a clean win.**

**SR-27: R1139's repair is held for step 4's FIRST COMMIT, not the closure.**
*Ruling applied:* FZ rule 7 (ambiguous wording resolved toward existing conventions).
*Why:* the repair makes three sites visible and therefore RED until §8b declares them, and
**EK3 forbids touching `docs/reports/R1/step-3.md` after that report's final verdict**,
which verdict 47 now is. The declarations have nowhere to go until step 4's report exists,
and the guards read the report of the step the marker names. So the repair and its three
declaration rows are one commit, in step 4, which is what verdict 47 itself predicted —
"step 4's first commit carries a one-line parser repair and three declaration rows instead
of a list entry". The verified patch is held rather than the work repeated; `git apply
--check` passes at `779e79a`.

**SR-28: the locked plan's step numbering contradicts itself, and I did not adapt to it
silently.**
*Ruling applied:* ESCALATED as a plan defect — NOT resolved under FZ rule 7, because
CLAUDE.md § Working agreement is explicit: "If execution reveals that the locked plan was
wrong, stop and say so — do not silently adapt the plan while implementing it."
*Why:* `docs/milestones/R1.md` says at line 54 **"Four steps, not three (FR2, FR3, FR4).
The renumbering is below."** and then its section headers still read
**`FL1 — STEP 1`, `FL2 — STEP 2`, `FL3 — STEP 3`** — three steps, with FL3 as step 3.
But step 3 is the step that just closed under verdict 47, and its work was FL2's gate plus
the report; FL3 has not started. Under the four-step reading FL3 is **step 4**, which is
what the step-3 report's own §9 says and what verdict 47 assumes ("a step 4 the plan
estimates at 1.5–2 days").

So the renumbering was announced and the headers were never updated. **Two readings of a
locked plan disagree about which step FL3 is**, and the one that is written in the headers
is the one that is wrong. I am not starting FL3 against it. It needs a standalone `plan:`
commit renumbering the headers to four steps before step 4 opens — a plan amendment,
recorded, not an inline edit made while implementing.

**SR-28 IS WRONG, AND THE CLAIM ABOVE IS LEFT STANDING WITH THE CORRECTION BENEATH IT**
(the SR-16 convention: a refuted ruling is corrected, not rewritten, so a later reader sees
what was believed as well as what is true).

*Corrected under GB1, 3 November.* The plan does **not** contradict itself. Section 3's own
rows have read `Step 1`, `Step 2`, `Step 3`, `Step 4` all along, with **Step 4 — guide and
witness (FR4)**; the renumbering was announced *and carried out*. The three lines I quoted
as "its section headers" are **directive FL's own words, inside `## 1. The directive,
verbatim`** — I read a verbatim quotation as the plan's structure.

**The mechanical cause, because it is reusable and the misreading was not carelessness:**
that quotation is **unfenced**, and FL's `**FL3 — STEP 3: USER GUIDE AND WITNESS**` renders
identically to one of the plan's own bold step rows. The first fence in the file opens ten
lines *after* section 1 ends, so nothing in the rendering distinguishes quoted text from
plan text. The figures are in `218730a`'s message, re-run at that commit.

**What GB1 authorised therefore had no target**, and I did not manufacture one. GB1 asked
for the header diff old → new; there is none, and inventing one to satisfy the instruction
would have been the silent plan adaptation SR-28 was right to refuse even while being wrong
about what it had found.

**SR-29: the supersession is carried by a NOTE above the quotation, not by renumbering it.**
*Ruling applied:* FZ rule 7 (ambiguous wording resolved toward existing conventions).
*Why:* under FP0 a verbatim record is never rewritten. Renumbering FL's quoted `STEP 3` to
`STEP 4` would have falsified the record of what FL said in order to fix a *rendering*
problem. The convention already in the repository is a note carrying the supersession —
`docs/directives/README.md` does exactly this where FY5 supersedes FY1 — so the note names
FL's numbering as FL's, points at section 3 as governing, and leaves the quotation
byte-identical. The diff is `15 insertions, 0 deletions`; no step's content, condition,
scope or order moved. **The fence measurement and the line numbers are deliberately NOT in
the note:** a claim about this repository written in a plan is a test, a triple or deleted
(CW0), and R349 is that a line number shifts under the next insertion above it — this
commit moved the first fence from 150 to 165 as it was written.

**SR-30: seven local-only commits archived to `origin/archive/*` before confirming the
push state.**
*Ruling applied:* FZ rule 5 (self-found defect: fixed, with the measurement named).
*Why:* GB asked for a one-line confirmation that nothing is unpushed so the repo can be
moved off OneDrive. The sweep made that line **false**:
`git rev-list --all --not --remotes=origin | wc -l` printed **7**. Five were duplicates or
wip whose content is reproduced on origin, but **two were reviewer addenda whose text
existed nowhere on origin** — both self-corrections of 28 October, `37` and `64` non-blank
lines absent, written on side branches that were never fast-forwarded into F3. A fresh
clone would have dropped two verdicts. Pushing an existing reviewer-authored commit to a
new ref is not writing a verdict, so this is not a FZ (d) escalation; nothing under
`docs/reviews/` was edited and `scripts/write_verdict.py` was not bypassed. After the
archive the count is **0**, and the only remaining worktree dirt is `2728` deletions inside
`suite_count.py`'s own scratch trees under `%TEMP%`, which are a script's leftovers.

**SR-31: `docs/directives/GA.md` does not exist and I am NOT reconstructing it.**
*Ruling applied:* FZ rule 7, resolved toward the README's existing provenance discipline.
*Why:* GB cites `GA4` and `GA5`, and GA is recorded in no file —
`grep -rn "GA[0-9]" --include='*.md' docs/ CLAUDE.md` outside `GB.md` prints nothing, while
the same needle finds 8 inside it, so the needle is live and the absence is real. **This is
C25 one directive letter after FP0 was adopted for C25.** `FL.md` is reconstructed from a
session summary and the README says so, because a faithful summary existed; for GA there is
none. A record that invents a directive's wording is worse than a record that says it is
missing, so `GB.md` says it is missing and the README's provenance list says why.

*CORRECTED IN PLACE, 4 November 2026 (SR-16 convention).* **GA now exists.** Xabier
reissued its text as GC0 of directive GC and it is recorded at `docs/directives/GA.md`.
The ruling above was right and is now spent: the record was missing, nothing was invented,
and the gap was closed by the author rather than by me. `GB.md`'s section carries a
supersession pointer and its text is left standing.

**SR-32: the step-opening commit is labelled `# Revision 1` and is NOT a reviewed revision
under ES0.**
*Ruling applied:* FZ rule 7 (ambiguous wording resolved toward existing conventions).
*Why:* GB2 says this commit "returns for review at no step's cost", which is EQ0 plus EB4 —
it changes a gate, so it is reviewed, and the review is charged to no step's rounds. But
every generator and guard in this repository finds the newest block by its `# Revision N`
header, and `scripts/ci_section.py` anchors on that block's `Answers:` line. **Inventing a
different header to express "not a round" would have broken the anchor rather than
expressed the ruling**, so the header keeps the form the tools read and the report says in
its own first section that the header is not a claim on a round. ES0 counts REVISIONS, and
the count that matters is the reviewer's; the report asks it to rule on that basis
explicitly rather than leaving the arithmetic implicit. All three of step 4's revisions
remain available.

**SR-33: R1141 is corrected in step 4's report and NOT at the sentence's own site.**
*Ruling applied:* GB3's own routing, which is FZ rule 7 applied to EK3.
*Why:* the sentence lives at exactly one site, `docs/reports/R1/step-3.md:8914`, and that
report's final verdict is 47. **EK3 forbids a commit touching a step report after that
report's final verdict**, and it is mechanical rather than a preference: the guard compares
the newest commit touching the report against the newest touching the verdict, so even
reverting the content byte-identical leaves it red (`7 failed` three ways, one variable
moved). GB3 anticipates this — "if it lives only in the closed step-3 report (EK3), the
step-4 report carries the correction and points to it" — so section 3 of step 4's report
quotes the false sentence, states the narrow claim that was actually measured, and names the
site. **No id-shaped predicate is added to the reader**, which was SR-24's ruling and
verdict 47 endorsed it.

**SR-34: three more rows of R1123, and nothing was reshaped.**
*Ruling applied:* FZ rule 1 (FR1 only blocks) — the refusals fail CLOSED, so no wrong result
is possible and this is a ledger row rather than a finding.
*Why:* the hook refused three commands in this turn: a heredoc whose text quoted a verdict
path; a read whose only redirect was `2>/dev/null` beside a verdict-path mention; and the
heredoc that would have written the report's own assembly script, because the script names
the verdict file it reads. **Each time I used the editing tool instead** — never a reshaped
command, never an obfuscated path (FM1). The refusal keys on **a redirect operator plus a
mention**, not on the read: the same verdict path passed as an argument to
`scripts/carried_table.py` is allowed, and was. **I am not asking for the clause to be
relaxed; failing closed is right**, and the cost is that an assembly script which must name
the verdict it reads cannot be written with a heredoc at all.

**SR-35: GA's record is incomplete in two places and I am inventing wording for neither.**
*Ruling applied:* FZ rule 7, resolved toward the README's provenance discipline — the same
ground as SR-31, now applied to a record that exists but is partial.
*Why:* **GA6 has no text anywhere.** GC0's own heading says `GA6 replaced by GC5`, and GC0
does not reproduce it, so `GA.md` records the replacement and no clause. **And GB1 quotes
"my GA5" as "step 4, then FL3", which is not GC0's GA5** (priority is tool function;
apparatus and documentation beyond `USER_GUIDE.md` go to R2). Two different texts under one
number. I do not know whether GA5 carried both, whether GB1 pointed at another sentence of
the GA message, or whether the numbering slipped — **GC0 is what Xabier reissued, so GC0's
GA5 is what the file records**, and the discrepancy is noted rather than reconciled by
guess. Not an escalation: no published number depends on it, so FZ (f) is not reached.

*CLOSED, 7 November 2026 (directive GD1).* **Both gaps have text now, and neither came
from me.** GA6 is recorded verbatim in `GA.md` and is superseded by GC5. And GA5 was never
two texts: it was **one clause that lost a sentence** — GB1 quoted the order sentence it
was withdrawing, GC0 reissued the R2 rule that survived. None of the three readings I
offered was right, and the one I did not offer is the simple one. **The ruling itself
held**: inventing nothing left a gap the author could close in two lines, and inventing
something would have left a wrong record nobody could have checked against.

**SR-36: this commit is PUSHED, which GA2 would otherwise forbid.**
*Ruling applied:* FZ rule 7 — GC5 is the later and more specific instruction.
*Why:* GA2 is "push only immediately before invoking the reviewer (FP1) or at end of day",
and no reviewer is invoked here. **GC5 requires `git rev-list --all --not --remotes=origin`
to be 0 and then has Xabier clone to a non-OneDrive folder**, which is unsatisfiable if the
directive record is left local. GA2 resumes at the next round.

**SR-37: R1152's duplicate README line is fixed here rather than ledgered.**
*Ruling applied:* FZ rule 5 (a self-found defect is fixed) read against GC4 and GA1.
*Why:* `GB.md` appeared twice in the provenance list. GA1 says an apparatus defect that
cannot hide a blocking finding gets one ledger line and no investigation — but this is one
line in a file **this commit edits anyway** for GA and GC, and leaving a record wrong while
rewriting the paragraph around it is not a saving. No census of sibling entries was run,
which is the part of GA1 that governs. The remaining verdict-48 items (R1147, R1148,
R1150, R1151, R1153, R1154) stay for revision 2 under GC4.

**SR-38: `docs/USER_GUIDE.md` is a published deliverable that NO guard reads, so every claim
in it is a runnable command or a pointer to the test that holds it.**
*Ruling applied:* FZ rule 7, resolved toward BF0's existing convention, under GA1's freeze.
*Why:* `tests/test_tree_prose_consistent.py`'s `ROOTS` is
`("floatfea", "tests", "scripts", "docs/milestones", "docs/verification")` -- `docs/` at
large is not in it, so nothing mechanically checks a sentence in the guide, and it is
read by someone with no other source (FR4's witness reads ONLY this file). Adding a root
would be new apparatus and GA1 forbids it. So the discipline is in the document's form
instead: a figure is pasted from a run made in this clone with the command beside it, and
a behaviour nothing printed points at the test id asserting it. **Four of my own draft's
claims failed that form and were caught by applying it**, listed in the digest.

**SR-39: GC6's "superseded-row flag" is read as `superseded_FY3`, and the OTHER `SUPERSEDED`
marker is documented beside it.**
*Ruling applied:* FZ rule 7 (ambiguous wording resolved toward existing conventions).
*Why:* the phrase matches one thing in the repository literally -- `results/F6b/truss_sizing.csv`
carries a per-row `superseded_FY3` column and its own header calls it "the per-row
superseded_FY3 column". A reader of a `section=triangle` row there is reading a figure FY3
ruled unconservative. But a second, unrelated `SUPERSEDED` appears in the header of every
CURRENT artifact (FA1's generic `0.6*Fy` reference), and a guide that explained one and not
the other would leave a reader sure they had met the flag when they had met the other one.
Both are in § 6.6, distinguished. Not an escalation: no published number depends on which
reading GC6 meant, so FZ (f) is not reached.

**SR-40: the shipped example's `truss_sizing` comment was false and is fixed here.**
*Ruling applied:* FZ rule 5 (a self-found defect is fixed), with CW0 deciding the form.
*Why:* `examples/platform12_placeholder.yaml` said "`truss_sizing` is FT2.5 and still
refuses by name". It was true before FT2.5 shipped in step 3 and false after; measured by
running it, `truss_sizing: true` writes `truss_sizing.md` with 120 truss cells at exit 0.
CW0 is that prose in the source tree is a test, a triple, or deleted, so the replacement
names the two end-to-end test ids rather than making the claim again --
`test_END_TO_END_the_CLI_writes_required_section_md_with_both_max_U_values` and
`test_END_TO_END_truss_sizing_writes_its_artifact_and_DISCLAIMS_the_U`, both verified
present at this commit.

**SR-41: `floatfea export`'s "not implemented in R1 step 1" message is LEDGERED, not fixed.**
*Ruling applied:* FR1 -- a refusal whose message is unclear but whose outcome is right does
not block -- read with GC4's instruction to apply GA1.
*Why:* the message names step 1 as its scope and we are in step 4; FL2(c)'s naming half has
since shipped. The OUTCOME is unchanged and correct: the configuration is validated and the
command refuses rather than inventing dynamic inputs. Editing a user-visible refusal string
is a change to published behaviour with tests asserting on it, for no change in what any
user can do. **The guide says the step reference is stale rather than quoting it as
current**, which is the part that could otherwise mislead a reader.

**SR-42: R1156 -- the `C_m` clause attribution in a PUBLISHED caveat was wrong and is FIXED,
not ledgered.**
*Ruling applied:* FR1's second head -- "an input accepted and used other than as declared"
-- read with FZ rule 5 (a self-found defect is fixed with a named test row).
*Why:* `floatfea/cli.py`'s `TABLE_CAVEATS` said `C_m` multiplies the bending term in
"section 3.3.1's interaction", and that sentence is published in the header of `report.md`
and BOTH CSVs. `C_m` is in § 3.3.2's amplified form only -- `api_wsd.py` says so in its own
words at the `CM_JOINT_TRANSLATION` docstring, and `check_member` evaluates
`u_axial + cm * u_bending / (1 - f_a/F_e')` in the compression branch alone. So a
configuration's declared `code_check.Cm` was published as acting on the tension+bending
clause while acting on the compression one, which is FR1's second head exactly. **The two
clauses the old sentence ran together are both real**: the VALUE `0.85` is tabulated in
§ 3.3.1 case (a), the TERM it multiplies is in § 3.3.2, and the repair keeps both rather
than swapping one error for another. **NOT an FZ (c) escalation**: the code-check basis is
unchanged -- which clause applies to what did not move, no computed value moved, and the
regenerated artifacts differ only in that sentence and the wall clocks.

**SR-43: my own R1156 gate could not go red on a revert, and that was measured rather than
assumed.**
*Ruling applied:* FZ rule 5's "with a named test row", read with EQ0's reason for existing.
*Why:* the first version of the gate asserted the corrected sentence in the three
ARTIFACTS. Reverting `cli.py` left it PASSING, because the artifacts on disk had already
been regenerated and lag the source until someone runs the example. A gate that cannot go
red on a revert of the repair it guards is not holding the repair. It now reads
`floatfea.cli.TABLE_CAVEATS` as well, and the cycle is green / red on revert / green on
restore. **This is the EQ0 lesson arriving from the other side**: a green suite could not
see it, and only running the revert could.

**SR-44: the witness could not find the guide, and the guide is NOT where that gets fixed.**
*Ruling applied:* GA5 -- documentation beyond `USER_GUIDE.md` goes to R2 -- with FZ rule 7
on where a fix belongs.
*Why:* two causes, and the first is mine. **(i)** The witness's worktree was created from
`master` rather than from my `HEAD`, which is my setup error;
`git rev-parse worktree-agent-...` was `83f88be`, F1's closure commit. **(ii)** And that
accident produced the REAL new-user condition, which is the finding: `master` carries no
`docs/USER_GUIDE.md`, no `README.md`, and nothing pointing at either, so a reader handed
this repository at its default branch has no entry point at all. The witness recovered only
by `git log --all --name-only -- '*USER_GUIDE*'`, which is not a user action.
**A missing file cannot document its own absence**, so there is nothing to add to the guide;
the fix is a `README.md` on the default branch and GA5 routes it to R2. Recorded for Xabier
rather than written, and it is the second time this gap has been raised -- the first was my
own ledger note before the witness ran, and the witness is what measured it.

**SR-45: R1162 -- the published caveat's DIRECTION was non-strict and is FIXED, not ledgered,
although the reviewer ruled it a ledger row.**
*Ruling applied:* FZ rule 5 (a self-found defect is fixed with a named test row), read with
CZ0's EZ0 carve-out. The reviewer's ledger ruling is a floor on what blocks, not a ceiling on
what may be repaired.
*Why:* the caveat published in `report.md` and both CSVs said a larger `C_m` "RAISES the
compression utilisation", unconditionally. `check_member` forms
`u_combined = max(amplified, simple)`, so the response is **non-decreasing and flat below the
`C_m` at which the amplified form overtakes the simple one**. **Two published deliverables
disagreeing about the same monotonicity is the state worth one string edit**, and the
sentence it corrects is the one R1156 had just corrected on its other axis, so leaving it
invited a third round on one line. The repair is held by the existing R1156 row rather than a new one, and it reddens
on a revert of the source alone, on a revert of the artifacts alone, and on removal of the
`max()`. **NOT an FZ (c) escalation:** no clause changed, no computed value moved, `U` is
`1.71167` on both sides.

*Corrected in place, 2026-11-07 (R1167).* This entry first said `docs/USER_GUIDE.md`
section 4.6 "already said so", and it did not. The guide explains the two unmoved
`3.3.2 interaction` rows by their vanishing bending term at a TIP station, which is a
DIFFERENT mechanism from the `max()` overtake -- measured: both unmoved rows are already
`amplified` at the shipped `C_m = 0.85` with `u_bending` of `1.59e-10` and `1.72e-09`, while
all ten that move are `simple` at `0.85` and cross the overtake by `1.0`. So the guide was
imprecise in exactly the way the caveat was, both say *never lowers* now, and the
justification for the repair is the flat band at the test's own member rather than a
disagreement between two deliverables. The repair itself is unaffected; the causal sentence
attached to it was not measured, which is BG0 happening inside my own ruling.

**SR-46: R1163's blind band is ANSWERED BY MEASUREMENT and the gate is NOT re-aimed.**
*Ruling applied:* EH4 (a boundary is solved in both directions) with EK2 (a guard that fails
false is fixed, not extended) -- and FZ rule 7 on where a fix belongs.
*Why:* the reviewer measured that `test_R1156_...`'s compression control steps `C_m` by
`0.35` while the amplified form overtakes at `cm = 0.9757684714917533`, so the row is blind to
any `C_m` defect inside `[0.85, 0.9758)` at its chosen member. I reproduced the overtake to
the digit. **The repair is NOT to re-aim the row at the magnitude**, because the magnitude is
held elsewhere and I measured that rather than relaying it: injecting `0.85 -> 0.8585`, a one
per cent change, reddens two rows in `tests/verification/rung5/`. What the row was missing is
the band itself as a *statement*, so it now asserts that `C_m = 0.90` leaves the compression
utilisation EXACTLY where `0.85` does -- the published "non-decreasing" sentence as a control
rather than as prose -- and the `max()` ablation fires it. Recording a band and leaving the
gate aimed where it was aimed is a different act from widening it.

**SR-47: R1157 and R1158 are closed by WITHDRAWING the figure, not by re-citing it.**
*Ruling applied:* FZ rule 7 (resolve toward existing conventions) with CP3 -- the paste is the
last edit -- and the closing condition's own second branch, "or withdraws the figure".
*Why:* both were wall clocks in `docs/USER_GUIDE.md` quoting `results/R1/example/report.md`,
and `a596fa7` invalidated them by regenerating that file in the same commit that wrote the
sentences. Re-citing the committed value would have been correct for about one hour: this
revision regenerates `report.md` again, for R1162, and the figure would have been stale a
second time by the same mechanism. **A guide that quotes no committed wall clock cannot have a
stale one.** So section 3 says it quotes none and why, and section 8.7's reference diff prints
the row NAMES a reader should expect instead of the values -- which is also the check worth
running. The instance was the finding; the class is the repair.

**SR-48: the `docs/reviews/` hook refuses a READ of a verdict path, and I did not work around
it.**
*Ruling applied:* FM1 -- never construct a command to get past a hook -- with GA1, which gives
an apparatus finding one ledger line and no investigation.
*Why:* to reproduce the reviewer's `+6 rows over 3 paths` figure at `66c7331` I needed that
commit's newest verdict file, and `git show 66c7331:docs/reviews/R1/step-3.md` redirected into
the scratchpad was **refused by the `PreToolUse` hook**: the clause covers Bash, and a command
mentioning the path reads as a write whichever direction the bytes travel. Rephrasing it to
get past the match is exactly what FM1 forbids, so I did not. **The consequence is stated in
the report rather than hidden:** the `66c7331` figure is cited as the reviewer's own
measurement, at its verdict line, and the figure I measured myself is at my own commit --
`+11 rows over 7 paths, 0 lost`. One ledger line, no hook change; `.claude/hooks/` is not
editable inside a step commit in any case.

**CORRECTED IN PLACE, 8 November 2026 (R1169, directive GE2).** The ruling above --
*I did not work around the hook* -- stands and was right. **The reason I gave for it is
wrong, and the figure was reproducible all along.**

*What the hook actually does.* FX1 changed the clause to extract redirect TARGETS and test
each one, precisely so that a read is not refused for naming the path. A `git show` of a
verdict blob into a LITERAL scratchpad path is **ALLOW** -- measured by running it:

    git show 66c7331:docs/reviews/R1/step-3.md > <literal scratchpad path>
    ->  23626 lines written

and `cp` of a verdict is **DENY**, because a mutating verb anywhere in a command naming the
directory is write intent. So "a command mentioning the path reads as a write whichever
direction the bytes travel" is false; it was true of the form the clause FX1 replaced.

*What refused the command I actually ran, which is the part worth keeping.* My target was
`$S/...`. R1107 added `UNRESOLVED = r"[$\x60]"`: a target the hook cannot RESOLVE is a target
it cannot clear, because three matrix rows had written a verdict through a variable, a
backtick and a dollar-paren substitution. **The refusal was real and the hook was right** --
it just had nothing to do with `git show`, with reads, or with the directory being named.
Spelling the path out is not a workaround; it is the hook telling me to say where the bytes go.

*And the figure reproduces exactly, at the commit it belongs to (BP0).* Same probe, with
`66c7331`'s own newest verdict as `VERDICT_TEXT`, one variable -- the stemless-dotfile
alternative in `_SITE`, `_is_a_site` untouched:

    NEW rows 2261   OLD rows 2255   gained 6   lost 0
    distinct paths gained: 3
        .gitattributes   <- R959, R967, R975, R1139
        .gitignore       <- R1139
        .gitkeep         <- R1139

The reviewer's `+6 over 3` is confirmed and is now mine as well as its.

*The lesson, which is the one line this entry is worth:* **I inferred a hook's rule from one
refusal instead of reading the hook.** FM1 says do not rephrase past a refusal; it does not
say do not read the file that issued it, and the hook's own source names over-refusing a READ
as the mistake it has made four times.

**SR-49: a heading anchor that exists in BOTH revisions duplicated 3610 lines of the report,
and nothing in the suite would have told me.**
*Ruling applied:* FZ rule 5 (a self-found defect is fixed) with FZ rule 7 on form -- and the
repair is the anchor's SCOPE, not the one edit that tripped over it.
*Why:* the script that regenerated revision 2's section 6 did
`start = text.index("## 6. The findings this revision answers")` and
`end = text.index("## 7. The ledger rows still open")`. **Both revisions carry a section 7
with that heading**, so `end` resolved inside REVISION 1, came out BEFORE `start`, and
`text[:start] + new + text[end:]` appended revision 1's section 7 onward -- including the
whole of revision 2 -- a second time. The file went to 8146 lines with two
`# Revision 2` headers. **What caught it was the NEXT edit refusing**: a title replacement
asserting `count == 1` found two. No guard in this repository compares revision count or
would have reddened on it -- `_newest_revision()` takes the LAST `^# Revision \d+` mark, so
the duplicate was the one being measured and every report guard was green on it.
*The repair:* the block was excised by offset between the two `^# Revision 2 ` marks, the
surviving block's fourteen headings were listed to confirm it is the intact one, and section
6 was regenerated **inside the newest revision's slice only**. Every editing script in this
turn asserts `count(old) == 1` before replacing, which is what made the failure loud one edit
later rather than silent at the commit; the one script that used `index()` instead is the one
that did the damage.

**SR-50: GE says "revision 2" where revision 2 is already reviewed, and I read it as REVISION
3 without asking.**
*Ruling applied:* FZ rule 7 -- ambiguous wording resolves toward existing conventions -- and
explicitly NOT FZ (f).
*Why:* GE1, GE4 and GE's target line all name revision 2. Revision 2 was pushed at `6876854`
and passed at `c88b0c0`; step 4 stands at 1 of 3 under ES0. GE was written against GD2's
state, where revision 2 was still owed. **FZ (f) is for two readings that give different
PUBLISHED NUMBERS**; here one section heading differs and no number does, so rule 7 governs
and the cost of asking would have been a round. Recorded in `docs/directives/GE.md` and in
`6ffaaac`'s message so the reading is checkable rather than silent.

**SR-51: GE4 asked me to record three statements about how a verdict reaches the branch, and
the second is false of this repository, so I escalated instead of writing it.**
*Ruling applied:* GE4's own instruction -- "if that is not what happens today, describe what
does happen and escalate rather than inventing a procedure" -- with FZ (d).
*Why:* GE4's second bullet is "the reviewer commits it in ITS OWN worktree". Measured:
`git reflog show HEAD` records the verdict and corpus commits as `commit:`, not as a
fast-forward, and `git worktree list` has all three reviewer worktrees detached with only
`C:/dev/floatfea` holding `[F3]`. **The reviewer runs `git commit` in the implementer's
tree**, because a detached worktree cannot move `F<n>` and `git branch -f` is refused while
the branch is checked out elsewhere. The candidate fix -- reviewer commits detached, the
implementer fast-forwards -- would put the implementer's hands on the commit that gates it,
which is what the separation exists to prevent. So `docs/SUPERVISOR.md` § FV2 carries the
MEASUREMENT and the escalation, and no procedure is written. The reviewer has now raised this
in two consecutive verdicts; it is Xabier's.

**SR-52: an ablation whose restore is `git checkout --` can only be run against COMMITTED
work, and mine was not.**
*Ruling applied:* FZ rule 5, on a defect in my own verification rather than in the code.
*Why:* to show R1168's repair was held by a row, I ablated the caveat by editing the
already-modified working file and restored with `git checkout -- floatfea/cli.py`. **The
repair was uncommitted, so the restore reverted THE REPAIR.** Two further arms were then
measured on a tree with no repair in it, and both reported the source assertion firing for a
reason that had nothing to do with the ablation. Caught by `git status` not listing
`floatfea/cli.py` where it should have. *The repair is the ORDERING, which is the reusable
part:* commit the repair, then ablate against the commit, where restore and repair are
different operations. All three arms re-run at `af9c6aa` and the figures are in revision 3 § 2.

**SR-53: revision 2 published that FT2.7 is NOT BUILT, twice, and it is built -- and I was
drafting an FZ (e) escalation on it.**
*Ruling applied:* FZ rule 5 with EK3 on the container -- revision 2 has a final verdict, so
the correction goes in revision 3 and not in place.
*Why:* `pytest -q tests/regression/test_ft27_topology_solve.py` is **9 passed in 410.34s**,
and step 3's interim-check verdict had already ruled R867-R870 "WORKED ... no longer blocking
by name", with the eight topologies closing as 3 run + 3 refused + 1 refused at build + 1
unchanged. **The triple under my sentence read `claim: what is NOT built` /
`cmd: grep -c 'FT2.7' docs/milestones/R1.md` / `out: 14`** -- a command that counts how often
a PLAN mentions an id and cannot refute a claim about what the TREE holds, whatever the tree
does. CW0's own words: a triple whose command cannot fail is not a triple. **FT2.7 is tool
function, so GA5 does not route it to R2 and FW0 refused to move it**, which is why the
sentence pointed straight at an escalation: R1 due 10 November with a gate unbuilt. What
stopped it was reading the verdict that ruled the item. No guard would have.

**SR-54: three witness runs, and I stopped there although the defect count had not
converged.**
*Ruling applied:* GE1's own termination condition -- "until a run completes with no help" --
with FR1 on what a round may be spent on.
*Why:* runs 1, 2 and 3 each reproduced all five fixtures exactly and each finished with no
help, so the condition was met three times over. The defect count was **5, then 2, then 4**:
not converging. A fourth run would almost certainly find more, and every one of the nine was
in FR1's explicitly non-blocking class -- prose and figure wording -- and not one changed a
computed number. **The non-convergence is recorded as a measurement in `docs/closure/R1.md`
§ 1d rather than treated as a reason to keep going**, because it is R1165 seen from the other
side: a prose deliverable that no guard reads has no bound except a reader, and each reader
finds a different handful.

**SR-55: run 3's two-reference finding is repaired in the GUIDE and ledgered for the TOOL,
and I did not repair the tool.**
*Ruling applied:* GE1's "nothing else of substance" with FR1's blocking test.
*Why:* `floatfea/model/platform.py:879` gates the per-body density finding on
`density > basis.RHO_STEEL` -- a constant that does not follow a declared `rho` -- while
*Declared, and what became of it* compares against the declared nominal. At `rho: 7000` that
is **four bodies flagged against five**, with `platform` at `7146.0` between the thresholds,
and **every published row is md5-identical at either `rho`**. So no number is wrong and no
input is used other than as declared: it does not block under FR1. The guide claimed one
reference and now names both, with that measurement. **Changing a published deliverable's
prose is outside what GE1 authorised for this revision**, so the tool half -- that neither
sentence in `report.md` says which reference it used -- is a ledger row for the reviewer to
rule rather than a repair I make on my own judgement.

**SR-56: two figures of mine nearly came from runs that had not moved the variable they were
about.**
*Ruling applied:* FZ rule 5, and CP3 -- the paste is the last edit, which is useless if the
run underneath it did not do what the sentence says.
*Why:* my first `rho` run substituted `^  rho: 7850` against a file whose line is
`    rho: 7850.0` with a trailing comment, so it changed **nothing**, and the governing `U`
came back unchanged -- **which is exactly what a successful run looks like here**, since the
whole point of the finding is that `rho` moves no published row. The control that caught it
was grepping the temporary config for the value I believed I had set, not the result. Then
the output landed in `examples/results/` and I looked under `results/`, which
`docs/USER_GUIDE.md:128` documents -- relative paths resolve against the configuration file's
own directory. *The reusable part:* when the expected outcome of a change is "nothing moves",
a run that did not apply the change is indistinguishable from a successful one by its OUTPUT,
so the check has to be on the INPUT.

**SR-57 -- CORRECTED IN PLACE, 9 November, after verdict 54's R1178.** The sentence this
entry gives as its mechanism -- *"so a row governed by `3.2.4 shear` is flat in C_m however
large its bending term"* -- **is FALSE**, and it is false for the reason the entry itself is
about: it is a universal over an axis I had not swept. A member governed by `3.2.4 torsional
shear` at `C_m = 0.85` with `U = 0.818471` is governed by `3.3.2 interaction` at
`U = 1.639720` by `C_m = 2.00`, bending term unmoved, inside `MOMENT_REDUCTION_CM`'s own
declared bounds `("-", 0.1, 2.0)`. **The census in this entry is correct and unchanged** --
7 of 32 rows amplified, all 7 flat, 5 shear-governed; what was wrong is the mechanism
attached to it. The repair this entry describes, three conditions and no count, is itself
retired by R1178 and replaced by the closed form `max(B, a + C_m*s)`, where the published
column's flatness is a question about where the kink `(B - a)/s` falls and not about either
published column. Corrected in place rather than rewritten, per the SR-48 precedent (R1169).
The original entry stands below.

**SR-57: the repair of a count was itself a count, and the rule I am taking from it is to
state the CONDITION.**
*Ruling applied:* FZ rule 5, on a defect in a published deliverable found by the reviewer one
commit after I shipped it (R1174).
*Why:* R1168's repair replaced "RAISES it wherever the amplified form governs" with "FLAT in
two places". **There is a third place and it is the dominant one on the shipped table:** the
published `utilisation` is the MAXIMUM over clauses and C_m enters only `3.3.2 interaction`,
so a row governed by `3.2.4 shear` is flat in C_m however large its bending term. My own
census: 7 of 32 rows `amplified`, all 7 flat, 5 of them shear-governed with `u_bending` up to
`3.84e-3`. **Two of this sentence's five corrections were counts or universals over an axis I
had not swept**, which is what they had in common; and verdict 51 had offered "or names which
column it means" for exactly this case, so the disjunct I did not take was the one that was
about it. *The repair:* the caveat states three conditions and says explicitly that no count
is given, because how many rows are flat is a property of the table and not of the clause.
The test pins the condition's words AND asserts the old wording is gone, so the caveat cannot
carry both forms at once.

**SR-58: four line citations went stale inside one turn, and the remedy is to cite by name.**
*Ruling applied:* BP0, with FW0's own parenthetical about what a line citation in a living
document is worth.
*Why:* one assertion in `tests/regression/test_r1_published_artifacts.py` is `:471` in the
verdict, `:488` where I measured it at `af9c6aa`, and `:514` at the revision commit -- three
numbers, one assertion, one round. `docs/USER_GUIDE.md`'s C_m qualifier moved from `:260` to
`:298` under four edits; at the end `:260` read "`candidates`, and it is tubes." And the
reviewer's own citation of the density gate at `platform.py:879` is the `findings.append(` on
the line after `:878`. **None of these was wrong when written and all four were wrong when
read.** *The rule:* cite the expression or the assertion BY NAME, and give a line number only
with the commit it was taken at.

**SR-59: the clause LABEL and the published NUMBER are two independent expressions, and I
ledgered it rather than building against it.**
*Ruling applied:* GA1 -- an apparatus or latent-fragility finding is fixed only if it could
hide a blocking finding or make a wrong engineering result look green -- with FR1.
*Why:* my first revert arm for R1174's new row injected a C_m factor into `check_member`'s
`candidates` dict and **the row passed**. `candidates` decides `governing` only;
`utilisation` is a property over `u_axial, u_bending, u_shear, u_torsion, u_combined`. So a
change to one list and not the other would publish a clause label that does not match the
published number, in both CSVs and the report. **No defect today** -- the two are built from
the same five quantities -- and no guard is added, because that is new apparatus and the
freeze holds until R1 is tagged. Aimed at the FIELD instead, the row fires:
`2.106579274469036 -> 4.956657116397731`.

**SR-60: the hook refused a commit message and this time I knew the rule instead of inferring
it.**
*Ruling applied:* FM1's own remedy -- "use the editing tool or stop and ask" -- with R1169's
correction to SR-48.
*Why:* my R1174 message named the reviewer's corpus directory and contained a backtick
immediately after an arrow. R1107's `UNRESOLVED` clause reads a target it cannot resolve as a
write it cannot clear, so the hook denied it, **correctly**. SR-48 met the same refusal and
inferred a general rule from it; this time I could name the clause, so the response was
FM1's prescribed one -- write the message to a file and commit with `-F`. **No rephrasing to
slip the match**, and the cause is stated in the message rather than guessed at. This is what
R1169 bought.

**SR-61: I withdrew a finding of my own rather than publish it, because the reviewer refuted
it by measurement.**
*Ruling applied:* BP0 -- a figure whose rule moved is regenerated or withdrawn -- applied to a
claim rather than a figure.
*Why:* I had found the flat band's equality assertion shadowed under every one-line ablation I
could construct -- four tried, each caught by an earlier assertion in the same test -- and had
drafted it as a fact about the gate's structure. The reviewer's fifth arm,
`simple = cm * f_a / (ALLOWABLE_TENSION_FACTOR * fy) + u_bending`, keeps the form guard true
and reddens the band. **My four arms were not the right four.** Recorded as a withdrawal in
revision 3 § 4 rather than dropped, because **a published claim that a gate is weak costs as
much as a published claim that it is strong**, and a reader who found the withdrawn sentence
later would have no way to know it had been refuted.

**SR-62: revision 3's guards went green only after four rounds of repair in the working tree,
and all four were real.**
*Ruling applied:* FZ rule 5 on each, and CP3 on the order -- generate, edit, re-run, paste.
*Why:* before the commit, the three report-parametrised files reported 132 failures. Not one
was a boundary red: 7 numbers in prose with no command in their own section; **97 named sites
with no `no change` declaration**, which is the "half of an item is not the item" rule;
**20 carried pointers aimed at REVISION 2's section numbers**, where the guard's own message
says "a rotation of pointers between rows looks exactly like this"; a missing `## 0a` rounds
table; and a run id whose conclusion I had written as "is `success`" where R444 requires the
WORD. Fixed to `407 passed, 0 failed` **at the report's own state**, which neither of the two
previous revisions achieved -- so for the first time in this step neither EG3 boundary state
arises and the FS1/FT1 predicate is not reached.


**SR-63: SR-57's own stated mechanism is corrected IN PLACE with a dated block rather than
rewritten.**
*Ruling applied:* FZ rule 7, toward the convention this log already has.
*Why:* R1169 established that an SR entry whose reason was wrong is corrected in place and
dated. The log records what was ruled AND why; replacing the why silently destroys the only
evidence that a ruling rested on a bad reason, which is the thing a later reader most needs.

**SR-64: the first draft of R1178's repair carried a universal of its own, and it is reported
as a self-found defect rather than quietly fixed.**
*Ruling applied:* FZ rule 5 -- a self-found defect is fixed with a named test row and
reported.
*Why:* I wrote "THE ONLY ROWS FLAT AT EVERY C_m ARE THOSE WITH s = 0", then ran the
reviewer's batch 52 against it rather than against my own fixtures. **Entry 9 is the shipped
gate's own shear fixture: `s > 0`, and flat across the whole declared domain, because its
kink is at `3.04` and the domain stops at `2.0`.** True over the reals; false under the
reading a reader of the declared bounds has. That is R1178's shape inside the repair of
R1178, and the fourth consecutive correction of this sentence to be true only at the
configuration its author chose. Nothing had shipped, so it could have been fixed silently --
and the measurement is the whole value of it, so it is in the commit and in the revision.
The caveat now states the kink and no universal except the one the kink gives.

**SR-65: L7's withdrawal corrects every place that carried the false premise EXCEPT revision
3's own text.**
*Ruling applied:* FZ rule 7, and EK3.
*Why:* I ruled the two-reference density finding a ledger row on the premise that neither
sentence in `report.md` names its reference. Re-running the tool at `rho: 7000` shows both
do -- "ABOVE steel at 7850" and "ABOVE the declared nominal". The premise is withdrawn in
`docs/closure/R1.md` and in the 8 November digest, and in revision 4's prose for the third
place, because EK3 forbids touching a step report's earlier revision after its verdict and
the mechanical reason EK3 records is that any such commit reddens the guard whatever it
writes.

**SR-66: L5's phantom citation is NOT guessed into an `HSP:` prefix.**
*Ruling applied:* CLAUDE.md section "When you are stuck" -- say so rather than produce a
plausible value.
*Why:* `docs/closure/F0.md:122` cites `docs/m11-platform-plan.md:637`, which has never
existed on any branch of this repository -- `git log --all --` for the path returns nothing.
Line 98 of the same file uses the `HSP:` prefix for a cross-repository citation, so a missing
prefix is the probable cause, and no HSP checkout exists on this machine, so "probable" is
all it is. The artifact is F0's and EK3 puts it out of this step's reach in any case.
Recorded as an R2 item with the measurement rather than corrected on an inference.

**SR-67: the closed form is checked with EXACT comparisons, so no new tolerance is introduced
in the last revision ES0 allows.**
*Ruling applied:* FZ rule 3 -- a named tolerance with a counter for every new comparison.
*Why:* the natural check of `utilisation(C_m) = max(B, a + C_m*s)` is a relative-error
threshold, which under rule 3 means a value in `floatfea/tolerances.py` with a counter beside
it, derived and justified, in the one revision this step has left. What ships instead is
exact: monotonicity over 191 samples by `<=` on floats, exact equality at the declared ends,
and the caveat's two published digits re-derived and compared as strings. The closed form's
`3.39e-15` agreement is published as a MEASUREMENT in the report, where a figure needs no
counter, rather than as a gate threshold. Rule 3 is satisfied by having no new comparison to
name.


**SR-68: R1184 is repaired in the closure commit rather than reopened as a round.**
*Ruling applied:* CZ0 -- the implementer fixes the whole closure list once, in the step's
closure commit -- with FR1 deciding what blocked.
*Why:* verdict 55 said in terms that R1184 is the one finding it would have blocked on under
CZ0 outside R1, and ruled it a ledger item because FR1's head does not cover it: the table's
nine figures are all correct and the defect is the REASON in one row. **Under FR1 a wrong
reason beside right numbers cannot produce a silently wrong result**, and the reviewer naming
which way it would have gone instead of smuggling it in is what FR1's last sentence is for.
Step 4 was at the ES0 cap in any case, so a round was not available to spend on it. Fixed at
its site, in `docs/USER_GUIDE.md`'s `Cm: 1.2` table, with the reason the corrected item 1
gives.

**SR-69: R1181's prose half is corrected in the CLOSURE ARTIFACT, not in the report that
carries the sentence.**
*Ruling applied:* EK3.
*Why:* § 10 of revision 4 says "the run was started by the push", which its own command
refutes for a report-only tip commit. The report's final verdict exists, and EK3's mechanical
reason is that ANY commit touching a closed report before a newer verdict exists reddens the
guard whatever it writes -- reverting content cannot help. EK3 already routes post-closure
prose to "the next report or `docs/closure/**`"; this took the second.

**SR-70 — CLOSED by GF3 (b), 9 November 2026, AND THE ESCALATION WAS MINE TO NOT HAVE MADE.**
GC2 had already ruled this, three days before I raised it: *"for a commit whose diff touches
only paths-ignored files, FP1 is satisfied by the concluded CI run at its nearest ancestor
that has a run, provided `git diff --name-only <ancestor>..<judged>` lists only paths-ignored
paths."* **Every measurement in the entry below is correct and the conclusion drawn from them
is wrong**: I framed the two remedies as "removing a `paths-ignore` entry" or "a no-op commit",
both of which break a standing constraint, when the ruling in force required neither. GF3 (b)
only has to make FP1's text cite GC2, and `CLAUDE.md` § *The judged commit always has a CI run*
now carries GC2 verbatim. **The lesson is specific: before escalating under FZ (d), read the
directive record for the question** -- which is what FP0 built it for, and what I did not do.
*The entry as written:*

**SR-70: the FP1/CK0 collision is ESCALATED rather than patched.**
*Ruling applied:* FZ (d) -- anything needing a standing constraint broken.
*Why:* **FP1's guarantee that the judged commit always has a CI run cannot hold for a
report-only tip commit**, because CK0's `paths-ignore` excludes `docs/reports/**`, which is
the only path such a commit touches. Measured: `gh run list` at `dc49552` is empty, while
`4750f07` -- code-identical outside `docs/reports` -- has a run whose `lint, unit and guards`
job is `success`. Satisfying FP1 would mean removing a `paths-ignore` entry CO3 and R361
argued for, or pushing a no-op code change to manufacture a run. **Both break a standing
constraint, so neither is mine to choose.** Recorded in `docs/closure/R1.md` § 0b and left
for Xabier; `scripts/ci_section.py` already carries `report_only()` for the reporting half.

**SR-71: the gate is NOT extended to read `docs/USER_GUIDE.md` (R1180).**
*Ruling applied:* FK2's apparatus freeze, and EK2.
*Why:* `ARTIFACTS` in `tests/regression/test_r1_published_artifacts.py` excludes the guide, so
the five figures the guide now carries -- `0.818471`, `1.639720`, `2.0034`, `3.04`, `0.98` --
are re-derived nowhere for it. All five are correct today and the reviewer checked all five.
Adding the guide to that set is a new surface for an existing guard, which is the shape FK2
freezes until R1 is tagged, and EK2 says a guard is repaired or deleted rather than extended.
**It is an instance of R1165 -- no guard reads the guide -- and not a new item**, so it goes to
R2 with R1165 rather than being built in a closure commit that no round reviews.

**SR-72: GF3 is written as TWO commits, not the one it asks for.**
*Ruling applied:* FZ rule 7 -- ambiguous wording resolved toward existing conventions -- with
`CLAUDE.md` § *The reviewer's own instructions are not edited inside a step* as the convention.
*Why:* GF3 says "one standalone `process:` commit" for five items. Item (c) sets CI's
`cancel-in-progress: false`, and `tests/test_ci_workflow_is_wellformed.py` asserts that value
is `True`, so (c) needs a `tests/` change. The standing constraint is that `docs/SUPERVISOR.md`
and `.claude/agents/` change **only** in a standalone `process:` commit, "never in a commit
that also touches `floatfea/` or `tests/`", and a change inside such a commit is a STOP-class
finding. **One commit cannot hold both.** So (a), (b), (d) and (e) are the `process:` commit and
(c) is its own, which honours the clause the rule exists for. **Not escalated**, because no
published number differs between the readings and FZ rule 7 covers exactly this; recorded here
and stated in the closure artifact rather than resolved silently.

**SR-73: the renamed CI test is renamed and inverted, not deleted, and the golden moves in its
own commit.**
*Ruling applied:* `CLAUDE.md` § Testing -- a golden change is regenerated in its own commit with
the reason in the closure artifact -- and the non-negotiable against deleting a test for a green
build.
*Why:* GF3 (c) reverses the behaviour `test_a_superseded_run_is_cancelled` asserts, so its NAME
becomes a false claim about the code, which is the CW0 defect. Keeping the name and inverting
the body would ship that sentence; deleting the test would drop a gate assertion. So it is
renamed and inverted, the assertion is kept in the direction the directive sets, and
`tests/goldens/collected_tests.txt` is regenerated separately because a rename is a removal plus
an addition to that guard. The reason is in `docs/closure/R1.md` § 0d as that rule requires.

**SR-74: `git config user.name` is `gating-supervisor` in the implementer's checkout, and it is
recorded rather than changed.**
*Ruling applied:* FZ (a) -- what blocks is FR1's head -- and the apparatus freeze.
*Why:* every commit of this milestone, implementer and reviewer alike, carries the same author
name, so `git log --format=%an` cannot tell the two sides of the loop apart. **It is not a
defect in the R1 record and it causes no wrong number**: the FV2 door is audited by the ref
graph and the reflog, not by the author field, and GF3 (a) makes that the mechanism outright.
But it does mean one obvious audit of the door does not work, so it leaves R1 as an observation
for Xabier rather than as a repair I make to the user's git configuration unasked.

**SR-75: the lock's `-e git+` editable line is NOT installed, and that is recorded as a
deviation rather than escalated.**
*Ruling applied:* FZ rule 7 — an ambiguous instruction is resolved toward the existing
convention — together with GI1's "from the pinned HSP worktree (tag `floatfea-ref-1`)".
*Why:* GJ1 says build the environment from `requirements-lock.txt` **exactly** and
escalate rather than substitute a version. Its fortieth line is
`-e git+https://github.com/xabi80/HSP.git@928ae474...#egg=floatsim`, and installing it as
written would clone HSP from the network into a fourth checkout, write an `egg-info` into
that clone, and put FloatSim at `928ae474` on the path —
`git merge-base --is-ancestor 928ae474 25de7ce` is TRUE, so that commit is an **ancestor
of the pin and not the pin**. Obeying the line literally would break the constraint the
environment exists to serve. **No version is substituted** — the same package is taken at
a strictly more pinned state, from the worktree GI1 names — so GJ1's escalation clause
("if a locked version cannot be installed … escalate with the exact pip error") is not
reached: there is no pip error, and every one of the other 39 lines installed at its
pinned version. Recorded in `docs/milestones/R2.md` §7a and reported at step 1 close.

**SR-76: the FloatSim-environment check REFUSES rather than re-execs.**
*Ruling applied:* FZ rule 2 — refuse rather than silently adjust.
*Why:* GJ1 requires every FloatSim invocation to use the locked environment. Two
mechanisms would satisfy that sentence: re-exec into `.venv-floatsim`'s interpreter when
the running one is not it, or refuse and print the command to re-run. A re-exec is the
more convenient and the less honest — the process that reports the result would not be
the process the user started, and a run whose environment was silently corrected is
indistinguishable in its output from one that was right to begin with, which is the whole
shape FQ3 was adopted against. So FloatFEA refuses by name, naming both interpreters.
It is also not new apparatus: it is one preflight in the command that invokes FloatSim,
beside the three DS0 refusals that already guard the worktrees.

**SR-77: SR-41 is CLOSED by GJ4, not by a decision — the message it ledgered no longer exists.**
*Ruling applied:* FZ rule 5 (a self-found defect is fixed with a named test row), read with
BP0 (a statement whose rule has moved is rewritten in the same commit).
*Why:* SR-41 ledgered `floatfea export`'s "not implemented in R1 step 1" refusal, correctly:
the outcome was right, the step reference was stale, and editing a user-visible refusal
string for no change in what a user can do was not worth a round. **GJ4 replaced the
refusal with the run, so the string is gone and the ledger row has no subject.** What went
with it is a whole subsection of `docs/USER_GUIDE.md`, which quoted that message and said
"today it refuses" — prose that would have been false the moment step 1 landed. It is
rewritten in the same commit, with both surviving refusals' output pasted from a real run,
and the new behaviour is held by `tests/unit/test_cli_export_refusals.py`.
*The reusable half:* a ledgered item can be closed by a later change rather than by a
later decision, and the ledger does not notice. SR-41's subject was a string; the string's
removal is what closed it.

**SR-78: GI3(e)'s CONFIG KEY is built in step 1 rather than ledgered, because its absence
made a shipped docstring false.**
*Ruling applied:* CW0 — prose in the source tree is a test, a triple, or deleted — read with
FZ rule 5.
*Why:* GI3(e) asked, in its own words, to "make it a config key with an env-var fallback".
R2 step 0 built the env-var half and the default, and `hsp_pin.worktree`'s docstring named
the key anyway: "`declared` (a config key, `floatsim.worktree_runs` /
`floatsim.worktree_stable`)". **No such key existed and `_reject_unknown` would have
refused one.** Measured: `grep` over every `worktree(` call shows no production site passed
`declared`, so the first arm of that decision table was reachable only from `tests/`, under
a docstring describing a key nobody could write — and GJ1 was about to add a second copy of
the same false sentence for the venv. The repair is three optional keys in the `floatsim:`
block, which is smaller than a paragraph explaining a dead branch, and it is what the
directive asked for in the first place. Held by three rows in
`tests/unit/test_cli_export_refusals.py`, including the inverted one: a FOURTH key is still
refused, so a typo like `worktree_run` cannot fall through to the environment.

**SR-79: step 1's closure is TWO commits, because verdict 71's closure list is not prose.**
*Ruling applied:* FZ rule 7 — ambiguous wording resolved toward existing conventions — read
with EQ0 and CZ0.
*Why:* Verdict 71 states that the closure commit "is PROSE ONLY, so EQ0 exempts it from
review". Six of the twelve ledger rows and three of verdict 68's five close only by changing
code or a gate assertion — R1264 a test row, R1265 a router arm, R1267 a guard's anchor,
R1269 a gate assertion, R1270/R1271 refusal positions and a message, R1275 a test's
construction, R1277 a comparison rule, R1281 a new refusal. Taking the verdict's sentence
literally would mean deferring nine real repairs to a list, which `CLAUDE.md` permits only
for items *still open at the cap* and which would also be scaling the work down without
being asked. Taking its INTENT — "the implementer fixes the whole list once" — means the
commit touches gates, and EQ0 then makes it reviewable at no round cost (EB4). So: `fe2c56c`
is the code and is REVIEWED; the artifact commit is prose and is not. The precedent is step
0, whose closure commits contained gate changes and were reviewed under EQ0 three times.

**SR-80: R1265's repair takes the EIGHTH two-readers instance as well as the seventh.**
*Ruling applied:* `CLAUDE.md` — "A closing condition that names sites is closed site by
site ... Half of an item is not the item."
*Why:* R1265's condition is the milestone-level arm. Adding only that arm left
`Closes: R2/step-x` — this milestone, a step form the regex cannot read — routing to the
step report in `_carrier` and to `docs/closure/R2.md` in the other reader. The grid went
from `agree 6 of 11` to `agree 10 of 11` with that one cell still diverging, and the cell was
found by EXTENDING the grid rather than re-running the reviewer's eleven values. Giving
`_carrier` the other reader's whole SHAPE — milestone clause off the split, then the step
form, then the milestone-level fallback — closes both and is three lines shorter than a
third arm bolted on. `agree 13 of 13`.
*The reusable half:* a divergence grid is a set the author chose. Extending it is cheaper
than the next instance.

**SR-81: R1267 takes NEITHER exit its condition named.**
*Ruling applied:* FZ rule 5 — a self-found defect is fixed with a named test row — read with
EK2's repair-not-extend rule.
*Why:* The condition offered `_SUITE` anchored to the LAST match, or to a marked line.
Anchoring to the last match only moves the shadow to the other end: a line APPENDED inside
the markers then answers in the true line's place, which is the same defect with the
direction reversed. `_suite_lines()` returns every match and the guard refuses anything but
exactly one, checked BEFORE the absence so two lines are not reported as none. It does not
make the record unforgeable — one false line still reads as true, and `docs/SUPERVISOR.md`
puts that class outside any gate's reach — it removes the case where the TRUE line is present
and hidden.

**SR-82: R1273 and R1279 are answered by a 27-minute re-run, not by the cheaper exit each
condition offered.**
*Ruling applied:* FZ rule 1 — what blocks is FR1 only — read with GJ5(b), which makes a wrong
statement inside a decision item for Xabier a blocking class.
*Why:* Both conditions offered a prose exit ("the sentence says which file it describes";
"or the sentence is narrowed"). The sentence in question — *"the difference does not reach a
published number"* — is the load-bearing claim in §1's escalation, and the whole decision in
front of Xabier turns on it. A narrowed sentence would have been honest and would have left
the decision resting on one figure. The re-run cost 26 min 54 s of wall time and produced the
measurement over all 1280 published rows, plus the `--out` repair verified end to end and a
provenance sidecar that §A4's run never reached. **A statement in a decision item is worth a
measurement even when the ledger would accept a sentence.**
*And the measurement refuted the sentence it was taken to support, which is the point:*
eight columns across the two CSVs DO differ in their printed digits at `4.6e-17` to
`8.5e-13` relative, so *"the difference does not reach a published number"* is too strong.
What it reaches is no DECISION column. The narrowed sentence would have left §1 claiming
something false; the measurement replaced it with something true and narrower.

**SR-83: R1272's one-variable cell is NOT run, and that is recorded rather than implied.**
*Ruling applied:* FZ rule 1 and BG0.
*Why:* Separating numpy `2.5.4` from scipy `1.18.1` needs a throwaway venv and a probe, and
§1's decision rests on cells E, F and G — the golden is recoverable at numpy `2.4.0` with the
threads unpinned — not on cell H. The condition's second exit is taken and the sentence now
says what the cell measured: that PAIR moves the result. The difference from SR-82 is which
sentence a decision rests on.

**SR-84: the 18 November digest is corrected by a DATED NOTE, not by editing its sentence.**
*Ruling applied:* FZ rule 7, read with BP0.
*Why:* R1273 named `docs/digests/2026-11-18.md` as a site because the digest repeats the
over-wide sentence. A digest is a dated record of what was known that day; editing the
sentence would make the record say that the measurement existed on 18 November, which is the
defect BP0 is about pointed the other way. The note carries the date, the measured
figures, and the sentence *"it did not hold as a measurement on the day this digest was
written"*.

**SR-85: section 14's escalation is recorded as CLOSED BY THE POLICY CHANGE, not as
answered.**
*Ruling applied:* FZ rule 5 and CW0.
*Why:* `h5py`'s `h5ac.cp313-win_amd64.pyd` now imports and the two rung-4 modules collect
their 17 ids. Nothing in this repository changed to make that true and no pin moved
(`constraints-dev.txt:71` is still `hypothesis==6.170.0`). Writing it as "resolved" would
credit the repository for a change outside it; writing it as "answered" would imply a ruling
was given. The artifact says which of the three options was taken, by whom in effect, and
that revision 2's cost line for that option was wrong in the direction that mattered.

**SR-86: `_newest_verdict_closes` KEEPS a name R1297 refuted, and the reason is the corpus.**
*Ruling applied:* FZ rule 7 -- ambiguous wording resolved toward existing conventions -- read
with the standing constraint that the implementer does not write under `tests/corpus/`.
*Why:* The name says "the newest verdict's" and the entry carrying the file's one `Closes:`
line need not be the newest entry; right now it is not, which is R1297. The rename is
declined because `grep -c _newest_verdict_closes` over the corpus is `1` in
`closure_artifact_published_as_green.txt` and `2` in `nothing_holds_the_routing_branch.txt`
-- the reviewer's own record of two past findings -- and the corpus is the reviewer's tree.
A rename leaves that record citing an identifier that no longer resolves, and the reviewer's
citation sweep reporting a phantom it is not permitted to repair. **A rename that breaks
somebody else's record to fix my own wording is the wrong trade**, and the name is in any
case right about WHICH verdict: FK1 allows one line, so the verdict carrying it is the
closing one. It is wrong only about position, and the docstring now states that in full.
*The residual, named rather than closed:* a later reader of the identifier alone still gets
the refuted mechanism. If the corpus references are ever retired by the reviewer, the rename
becomes free and should be taken.
**SR-87: SR-86's CONCLUSION STANDS AND ITS REASON IS REPLACED — nine sealed citations, not
two editable ones. The residual is STRUCK.**
*Ruling applied:* FZ rule 5 -- a self-found defect is fixed with a named test row -- read
with FZ rule 7, and applied to SR-86 itself.
*Why:* SR-86 declined the rename of `_newest_verdict_closes` because two files under
`tests/corpus/` cite the identifier and the corpus is the reviewer's tree. **That was a
census of two sites out of eleven.** The reviewer retired those two citations -- correctly,
since a corpus entry describes a shape and not an identifier, and they were the editable
ones -- and then censused the whole tree before claiming the rename had become free.
Measured, mine and the reviewer's independently:

    cmd  grep -rc "_newest_verdict_closes" docs/reviews/ | grep -v ":0"
    out  docs/reviews/F6b/step-1.md:2
         docs/reviews/R2/step-0.md:5
         docs/reviews/R2/step-1.md:2        -- NINE across THREE verdict files

A verdict file accumulates and is never rewritten (DX2: "each round is added and no prior
round is rewritten or removed"), in the one directory NEITHER party may edit. So the nine
are a strictly stronger constraint than the two SR-86 named: the two were retirable and the
nine are retirable by nobody. **SR-86's conclusion -- keep the name, let the docstring carry
the correction -- is right. Its reason was wrong, and its residual, "if the corpus references
are ever retired, the rename becomes free and should be taken", is struck: they were retired
and it did not become free.**
*The reusable half, and it is the third instance in one family:* R1301 was a census that
found three sites of six; R1302 was under-scoped from a grep whose own output already showed
the wider case; SR-86 named two citation sites of eleven. **All three are the same recorded
shape -- the collection the check inspects cannot contain what it is looking for -- and two
of the three were committed in the round that wrote up the first.** The repair in every case
was to widen the check, not to resolve to be careful.

**SR-88: THE R1288 ESCALATION IS WITHDRAWN, AND FZ RULE 7 IS WHY.**
*Ruling applied:* FZ rule 7 -- ambiguous wording is resolved toward existing conventions,
and applied WITHOUT asking.
*Why:* The closure artifact asked Xabier to choose between comparing the declared `hsp_tag`
against an authority and publishing the authority instead, on two grounds: that any
normalisation across the shapes would be "a convention invented to make a test pass", and
that `hsp_tag` is "compared on neither path". **Both were false at a named, reviewed,
on-the-ladder site** (R1307). `tests/verification/rung4/test_f4_g41_dynamic.py:295` asserts
`recorded.split()[0] == HSP_TAG` and its own comment documents the rule -- "the PIN is
matched as a prefix and the directory is reported" -- reviewed at
`docs/reviews/F4/step-3.md:148-163`. And `data/platform/buoy_centers_ref.json:7`, written
from `hsp_pin.HSP_TAG` by `scripts/export_buoy_centers_ref.py:209`, is reading 2 already in
force; `results/F6/floatfea_results_report.md:89-90` publishes the pin and the provenance
tag as two labelled facts. **With the convention named there is no ambiguity for a ruling to
settle**, and the two readings are not even exclusive: reading 1 is the comparison, reading
2 is what the field publishes, and this repository already does both in different files.
*What remains, and it is not an escalation:* step 2 compares under the shipped `split()[0]`
rule, publishes the authority in `results/F6`'s two-label shape, re-baselines the three R1
artifacts with the written reason `CLAUDE.md` asks for, and fixes the two shipped
configurations whose `floatsim.tag` carries a PROSE POINTER in a field named `tag` -- which
is the actual defect the shapes were evidence of. No engineering number moves.
*The reusable half:* **an escalation is a claim about the repository and takes a triple like
any other.** The two sentences this one rested on were the only two in that section nobody
had run a command against, and they were the two that reached Xabier.

**SR-89: SR-87's REASON IS THE SHAPE, NOT THE COUNT — and the count was wrong twice.**
*Ruling applied:* FZ rule 5, applied to SR-87 itself, and BP0.
*Why:* SR-87 declined the rename of `_newest_verdict_closes` and cited "nine citations across
three verdict files" as the measurement beside the `d31eb38` reviewer's settling reason.
**The count was ten at every commit that published it (R1313), and verdict 76 incremented it
again by citing the identifier itself.** So the number cannot be stated in a sealed record
and stay true: a verdict file accumulates (DX2) and the citations grow with every round that
names the identifier. **The settling reason never needed a count** — *a record rewritten to
track a later rename stops being a record of what was measured* holds at nine, ten or fifty,
and it was the reviewer's reason, which I put a figure beside and thereby made refutable.
*The reusable half:* **a count over a growing record is not a measurement, it is a
timestamp.** SR-87's conclusion stands; its figure is struck and replaced by the shape.

**SR-90: THE PIN COMPARISON NEEDS THREE DISPOSITIONS, BECAUSE `split()[0]` CRASHES ON THE
DESIGNED DEFAULT.**
*Ruling applied:* FZ rule 5 — a self-found defect is fixed with a named test row — applied to
a repair I had specified and handed to Xabier as settled.
*Why:* I recommended `recorded.split()[0] == HSP_TAG` as R1288's pin half, "measured rather
than preferred". Measured properly: it raises `IndexError` **iff** the value is blank, and
`''` is `floatsim.tag`'s designed default (`config.py:869`, `:1779`). Rung 4 is safe because
`assert recorded, "the provenance records no hsp_tag; EX0(a) requires it."` sits two lines
above it — **the rule works there because of the guard above it, and I carried the rule
without the guard.** And `bool('   ')` is `True`, so three spaces are published AS the
`hsp_tag` into the three R1 artifacts rather than falling to `"(not declared)"`.
*So the disposition is three and not one:* a declared tag matching the authority proceeds; a
declared tag disagreeing refuses by name; an ABSENT or BLANK one refuses by name — not
crashed on, and not published. Absent and blank cannot be folded together because the blank
one is truthy.
*The reusable half, and it is the session's own lesson pointed at me:* **a predicate copied
out of its context loses the guard that made it correct.** I spent this session recording
that defect in other people's work and then committed it in a design handoff.

