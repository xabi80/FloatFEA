# R2 step 1 — export (FL2(c), GJ4)

Answers: verdict 70 @ 4100e286f7b5b2589ece0a77295d60cfa0ccad1b

**REVISION 3 of GJ5(a)'s three. THIS IS THE LAST ONE, so step 1 closes at it.**

*The newest verdict is the FIRST entry of the step's verdict file, whose
`Reviewed commit:` line names `255bffdd0528173000a957c88b09712901d9c519` and which
`4100e28` committed — a **HOLD**, one blocking finding. **The number is DERIVED**, because
the reviewer does not number its own entries, and the derivation is in §11a rather than
here so it can carry the command that produced it.*

*Measured against **GJ4**, which opened this step, and **GJ5(d)**, which asks for decision
items and measured results first, one screen, with the evidence in an appendix. Schedule:
GJ sets no date for step 1 and FR0 kept R1's scope at the cost of the date; nothing in this
step slipped against a date it was given, because it was given none. **TWO things
escalate: §1, unchanged and still open, and §14, which revision 2 mis-costed and this
revision re-costs down to one file.***

**ONE SCREEN (GJ5 d).**

| | |
|---|---|
| **Decision for Xabier** | the committed npz regenerates **bit-identically at numpy `2.4.0` with the thread counts UNPINNED**, and at no other configuration measured — pinning the threads breaks it, and so does the lock's own numpy `2.4.4`. `2.4.0` is a **yanked** release and `floatfea export` pins the threads by design. **And the difference does NOT reach a published number**: the tool's own export gives the same governing utilisation, member, station, period and clause as the golden (§A4). **§1 states three options and takes none** — FQ3 forbids the re-baseline without your ruling |
| `floatfea export` produces the file from a FloatSim solve | **holds** (§3) |
| FL2(c)'s heading refusal fires, against the dataset's own covered set | **holds** (§4) |
| exporting the reference run reproduces the golden bit-exactly | **fails as the command runs it; the cause is now known exactly** (§1, §A2) |
| `floatfea run` gives `U = 1.71167` | **HOLDS on the exported file too** — same value, member, station, period and clause, although 36 of its 100 arrays differ from the golden. The round-off does not reach a published number (§A4) |
| **Second decision for Xabier, RE-COSTED** | **one file is still blocked and that is the whole of it.** The `hypothesis` exception landed and cleared both interpreters with no pin moved. `h5py`'s `h5ac.cp313-win_amd64.pyd` is blocked in both, costs two test modules and **two of FV1's four root guards**, and is the ONLY remaining one — the whole declared dependency set was enumerated, so this is a list and not the next item of a whack-a-mole. **Revision 2 mis-costed this and measured one interpreter without saying which** (§14, R1282) |
| **R1282**, verdict 70's one blocking finding | **answered** — §14 is re-measured naming `.venv/Scripts/python.exe`, the option table is re-costed with the `h5py` block, and the one disagreement I cannot re-take is recorded rather than asserted |
| **R1285**, the row I came closest to deserving a block for | **answered** — revision 2 read a CI job that NEVER RAN (`1 step: Set up job -> failure`) and published it as a green. Re-taken in a clean worktree at the verdict commit: **9 failed, 284 passed**, two causes, and "cleared" is distinguished from "changed state" (§9a) |
| **R1283, R1284, R1286, R1287** | **answered** — the per-subsection pointers (§7); the declared scale compared before the solve with two new rows (§12c); §6's suite table re-measured; the two-call-path sentence **withdrawn**, both paths pasted (§7) |
| **R1268**, verdict 69's one blocking finding | **answered** — the declared wave height and heading are compared against the engine's own, exactly, before the solve; the engine gained one reader for both and the command ASKS it (§12b) |
| **R1276**, FF0's item | **fixed in the next commit, as FF0 requires** — the skipped-STEP count no longer includes the runner's post-run halves, and §0 is regenerated at this revision's own anchor (§12a) |
| verdict 69's twelve ledger rows | listed with closing conditions for the closure commit; R1280 is answered early because its defect was a count standing in for a list (§13) |
| R1243, carried in blocking by GJ4 | **answered** — the chaining is stopped in both jobs, the guard asserts it, the CI section names skipped steps (§8) |
| new this step | `floatfea/floatsim_env.py`; the **config key GI3(e) asked for in its own words** and step 0 did not build, as the two worktree keys R1208 split it into plus GJ1's `venv`; four self-rulings; and this revision's own `design_wave()` and ten refusal rows |
| found in passing, carried to step 2 | a **GI1 violation**: `run_floatsim_design_waves.py` writes into the pinned worktree (§5a) |

*Every figure in that table is measured in the section it names, and nothing is measured
here.* The table is a map, not evidence.

```
claim  the sections this table points at, and that each carries its own measurement
cmd    grep -n "^## \|^claim " docs/reports/R2/step-1.md | head -40
out    each of §1, §3, §4, §5a, §5b, §8, §A1, §A2 opens a `claim / cmd / out` block;
       §2 and §7 carry one beneath their own table; §6 carries one for its counts
rule   `CLAUDE.md` § "Every claim carries its command": a claim without its command is
       not written.
judge  The map above repeats figures that are measured elsewhere in this file. It exists
       because GJ5(d) asks for the decision items first and one screen, and a reader who
       stops after this table should get the dispositions and know where each was taken.
```

---

## 0. CI at `255bffd`, the commit verdict 70 judged — conclusion **FAILURE**

<!-- generated: scripts/ci_section.py -->

Generated: `python scripts/ci_section.py`, anchored on verdict 70 at `255bffd` through the report's own `Answers:` line. Run `47258821756`, event `push`, conclusion **failure**.

| job | passed | failed | skipped |
|---|---|---|---|
| the verification ladder | 2583 | 2 | 0 |
| lint, unit and guards | 1250 | 9 | 1 |
| CI determinism -- leg | 0 | 0 | 0 |
| CI determinism -- ten legs agree | 0 | 0 | 0 |

**Job conclusions: 4 jobs, 2 not green.**

**2 job(s) SKIPPED, so unavailable rather than passing:** `CI determinism -- leg`, `CI determinism -- ten legs agree`. A skipped job measured nothing; its zeros are an absence of evidence and not a pass.

- the verification ladder (failure)
- lint, unit and guards (failure)

**Failing tests named in the log: 11.**

- `tests/test_report_carried.py::test_a_carried_row_points_at_a_section_that_discusses_it[R1268->12]` (lint, unit and guards)
- `tests/test_report_carried.py::test_the_report_carries_a_WHOLE_SUITE_count` (lint, unit and guards)
- `tests/test_report_guard_states.py::test_the_guard_survives_the_state[baseline]` (lint, unit and guards)
- `tests/test_report_guard_states.py::test_the_guard_survives_the_state[non_numeric_step_suffix]` (lint, unit and guards)
- `tests/test_report_guard_states.py::test_the_guard_survives_the_state[superscript_digit_step_number]` (lint, unit and guards)
- `tests/test_report_guard_states.py::test_the_guard_survives_the_state[draft_suffix_beside_a_step_report]` (lint, unit and guards)
- `tests/test_report_guard_states.py::test_the_guard_survives_the_state[step_number_is_the_empty_string]` (lint, unit and guards)
- `tests/test_report_guard_states.py::test_the_guard_survives_the_state[verdict_amended_after_the_commit_the_report_answers]` (lint, unit and guards)
- `tests/test_report_guard_states.py::test_the_guard_survives_the_state[zero_padded_step_number]` (lint, unit and guards)
- `tests.regression.test_f6_deliverable_agrees_with_itself::test_R756_the_SHIPPED_report_IS_a_regeneration_of_the_current_tree` (the verification ladder)
- `tests.verification.rung4.test_f4_g41_dynamic::test_the_npz_is_NOT_STALE_against_the_code_that_generated_it` (the verification ladder)

---

## 0a. Runs since the commit verdict 70 judged

<!-- generated: scripts/ci_section.py -->

Generated: `python scripts/ci_section.py --rounds`, anchored on verdict 70 at `255bffd` through the report's own `Answers:` line. Every run whose head is a commit in this round, from `gh run list --json databaseId,event,conclusion,status,headSha`. A run that reached no conclusion ABOUT THE CODE -- cancelled, or still running -- has **no result** and no job lines: it reached no verdict on anything, so no reason is attributed to it. A cancelled run IS `completed`, which is why the test is the conclusion and not the status (CX0, R449, R1130).

| run | event | head | outcome |
|---|---|---|---|
| `47264651189` | push | `4100e28` | **no result** (status `in_progress`) |

**AND THIS IS THE FIRST REVISION IN THIS SERIES WHOSE JUDGED COMMIT HAS ITS OWN RUN.**
Revision 2's §0 had to take GC2's report-only branch, because `e4e233c` touched only
paths-ignored files. `255bffd` has a run of its own: it was pushed together with
`fe67675`, which touches `tests/`, and GitHub builds the push tip. So the section is
anchored on the judged commit directly rather than on a code-identical ancestor, which
is what FP1 asks for and what CE1 was adopted after three rounds of not having.

---

## 1. FOR XABIER — the cause is found, and it is TWO conditions, neither of them the lock

**GJ1 ruled: restore the lock, do not re-base.** The lock is restored exactly, and it was
not what moved the file. **The golden is recoverable, at exactly one configuration: numpy
`2.4.0` — a YANKED release — with the thread count left unfixed.** Pin the threads, or move
to the lock's own numpy `2.4.4`, and it does not reproduce.

```
claim  which configurations regenerate the committed npz and which do not
cmd    scratch/one_case_probe.py -- export_case(10.0, 0.01) against case0/* of the
       committed npz, under SIX environments; max|a-b| / max|a| per array
out    cell numpy threads   coretype exact differ  accel      contrib/lam  resid_control
       A    2.4.4 pinned 1  Haswell    10     6   8.774756e-14 3.028683e-15 1.109519e-09
       B    2.4.4 pinned 1  unset      10     6   8.774756e-14 3.028683e-15 1.109519e-09
       E    2.4.0 pinned 1  Haswell    10     6   8.774756e-14 3.028683e-15 1.109519e-09
       H    2.5.4 pinned 1  Haswell    10     6   6.367170e-14 3.749798e-15 1.115298e-09
       G    2.4.4 UNPINNED  unset      10     6   6.652617e-14 4.326690e-15 1.109519e-09
       F    2.4.0 UNPINNED  unset      16     0        0            0            0
rule   Q8: a regeneration either reproduces the committed file or it does not; there is
       no tolerance on that comparison.
judge  **TWO VARIABLES MATTER AND THE GOLDEN NEEDS BOTH.** E -> F moves the thread pins
       alone and goes from six differing arrays to none. F -> G moves the numpy PATCH
       version alone, `2.4.0 -> 2.4.4`, and goes from none to six. So the committed file
       requires numpy 2.4.0 **and** an unpinned thread count, together.
       **AND PINNING NARROWS THE VERSION SENSITIVITY WITHOUT REMOVING IT.** A, B and E
       agree to every printed digit across numpy 2.4.0 and 2.4.4 and two kernel settings.
       **Cell H is what stops that being "pinning makes it version-independent"**: numpy
       2.5.4 PINNED differs from all three. Pinning buys agreement across a numpy PATCH
       release and not across a minor one, and F remains the only configuration that
       reproduces the golden.
```

**THE `worst` COLUMN ALONE WOULD HAVE HIDDEN THIS, AND IT NEARLY DID.** `resid_control`
reads `1.109519e-09` in A, B, E **and** G — identical to seven figures — because a residual
is a difference of near-cancelling terms and its relative scale is set by the cancellation
rather than by the drift. A table reporting only the worst value would have shown G as
indistinguishable from the pinned cells, and the conclusion drawn from it would have been
that the libraries are eliminated. **That is the conclusion the first version of this
section published**, on A, B and E alone, before cell G existed; it is wrong and this is
the correction. Reading the physical channels separately is what separates them.

**Three things follow, and the third is the decision.**

**(i) R1225's PUBLISHED DIAGNOSIS IS HALF RIGHT, WHICH IS WORSE THAN WRONG.** Its comment
in `scripts/export_f4_dynamic_inputs.py` — mine — says the ONE variable that moved was
`constraints-dev.txt`'s numpy/scipy pin. The pin IS a variable that moves the file: F and G
differ by the numpy patch version alone. What the comment gets wrong is "one". Step 0
reached it from a correct historical ablation (`cfb76ff` green, `9e1092a` red, threads
unpinned on both sides) and then measured today's red **with the threads pinned**, putting
a second variable into a cell meant to have one. The comment is corrected in this step to
name both, and to say what pinning actually buys: agreement across a numpy PATCH release
and not across a minor one.

**(ii) GJ1's PREMISE WAS ALSO NOT THE RIGHT ONE, AND IT IS WORTH STATING SEPARATELY.** HSP's
`requirements-lock.txt` is HSP's *test* environment, not the environment the golden was made
in.

```
claim  how far the lock is from the interpreter the golden was produced under
cmd    FLOATFEA_HSP_RUNS=... python scripts/export_f4_dynamic_inputs.py --covered-headings
out    REFUSED: cannot read the BEM dataset's covered headings -- this interpreter does
       not satisfy 17 of the lock's 39 pins.
         certifi 2026.7.22 / 2026.4.22      click 8.3.2 / 8.3.3
         hypothesis 6.152.1 / 6.170.0       pydantic 2.13.2 / 2.13.3
         pytest 9.0.3 / 9.1.1               ruff 0.15.11 / 0.17.1
         scipy 1.17.1 / 1.18.1              xarray 2026.7.0 / 2026.4.0   ... and 9 more
rule   GJ1: "Build the FloatSim run environment from HSP-runs/requirements-lock.txt
       exactly."
judge  Seventeen of thirty-nine, and `xarray` -- which reads the BEM `.nc` -- is one of
       them. The dev interpreter is what produced the golden, so "restore the lock" and
       "restore the environment the golden was made in" were never the same action. The
       refusal that prints this is itself a step-1 deliverable (§3): it is the preflight
       SR-76 asks for, and it names every pin rather than the first.
```

**Restoring the lock was reasonable and it did no harm** — the locked venv is strictly
better for GI1, because it carries no `floatsim` at all (§5b) — and it did not clear the
FQ3 reds, because it was never the same action as restoring the environment the golden was
made in.

**(iii) THE DECISION. The golden needs numpy 2.4.0 AND an unpinned thread count, and that
pair is not a configuration anyone would choose.** `floatfea/determinism.py` says why in
its own first paragraph: reduction order varies with thread count, so a floating-point sum
is not bit-reproducible unless the count is fixed. The measurement says the same thing
from the other side: the two unpinned cells disagree with each other over a numpy PATCH
release, while three pinned cells agree across that same patch release and across two
kernel settings. **Pinning is the more stable of the two and the golden is not in it** —
and it is not fully stable either, because the fourth pinned cell, at a numpy MINOR
release, disagrees with the other three. `floatfea export` pins, which is correct going
forward and is exactly what makes it unable to reproduce this particular file.

**And numpy 2.4.0 is a YANKED release.** `pip install numpy==2.4.0` prints
`Reason for being yanked: Backward compatibility bug`. Option 2 below therefore does not
just mean "stop pinning" — it means pinning the toolchain to a withdrawn wheel in order to
keep a file reproducible.

| option | what it costs | what it buys |
|---|---|---|
| **1. Regenerate the golden pinned**, recording the thread counts and the kernel in the provenance (both blocks now exist) | every figure downstream of the npz is re-based, and **FQ3 forbids this without your ruling** — but §A4 measures what that re-base actually moves, and the answer is nothing a reader sees: the same governing utilisation at the same member, station, period and clause | the file becomes reproducible, and GI5 step 2's bit-identical zero-change test becomes a test that can actually pass. **This is the option the measurements point at** |
| **2. Keep the golden**: stop pinning the threads AND pin numpy to `2.4.0` | both are needed and `2.4.0` is **yanked for a backward-compatibility bug**; the gate then stays green on this machine and nowhere else, and GI5 step 2's zero-change test becomes bit-identity between two unpinned runs, which nothing guarantees | nothing is re-based |
| **3. Keep both and retire the bit-exact comparison** in favour of a declared tolerance | a tolerance where Q8 says there is none, needing a written physical or numerical justification, and `CLAUDE.md` rejects one in the same commit as the code it rescues | the two configurations coexist |

**`R1223` and `R1225` are the two findings this section answers**, and they are answered
by being re-escalated with the cause measured rather than by being closed. R1225 is the
one whose own published comment was wrong; R1223 is downstream of it.

**I have not taken any of them.** FQ3's standing ruling is *"if the golden moves under these
pins, STOP and report rather than re-baselining"*, and nothing in this step re-based
anything:

```
claim  the committed npz is byte-identical to what was there, and so is the pre-move copy
cmd    sha256sum data/f4/dynamic_inputs.npz <...>/buoy/FLOATFEA/data/f4/dynamic_inputs.npz
       diff <(json.dumps(this provenance, sort_keys)) <(json.dumps(that one))
out    dea555d933fb9fd088213896f9ad38fd891f71dd8fab1d8381aa47fa57797f86  this tree
       dea555d933fb9fd088213896f9ad38fd891f71dd8fab1d8381aa47fa57797f86  the pre-move copy
       provenance diff           (empty)
rule   FQ3.
judge  The golden has not moved and nothing in this step moved it. The pre-move checkout
       at `.../buoy/FLOATFEA`, left behind when the repository moved to `C:\dev\floatfea`,
       carries the same bytes and the same sidecar.
```

**§A4 IS THE MEASUREMENT THAT MAKES THE CHOICE CHEAP, AND IT IS TAKEN.** The tool's own
export differs from the golden in the same way these cells do — every input bit-identical,
every solve output differing at round-off — and **`floatfea run` on it publishes the same
governing utilisation, at the same member, station, period and clause.** So the difference
the bit-exact gate refuses on **does not reach the number anybody sizes steel against**.
That is the argument for option 1: what would be re-based is round-off below published
precision, and what is bought is a file that regenerates. §A4 carries the figures.

## 2. What step 1 built, and the gate GI5 sets for it

**GI5 step 1's gate has FOUR clauses and they are reported separately, because three hold
and the fourth is what §1 is about.** "Two halves" is how this paragraph read while the
last row was still pending; the gate has always had four.

| half | state |
|---|---|
| `floatfea export` produces the dynamic-inputs file from a FloatSim solve | **holds** — §3 |
| the heading refusal at `cli.py` gets its input and fires | **holds** — §4 |
| exporting the reference run reproduces the golden bit-exactly | **FAILS** — §1, escalated |
| `floatfea run` on that output gives `U = 1.71167` | **holds** — §A4 |

```
claim  the suite behind the three halves that hold
cmd    pytest tests/unit/test_cli_export_refusals.py
              tests/unit/test_floatsim_env.py
              tests/unit/test_export_sensitivity_note.py
              tests/regression/test_export_config_matches_the_placeholder.py
              tests/unit/test_hsp_worktree_resolution.py  -q -p no:randomly
out    62 passed
       -- 16 + 23 + 4 + 9 + 10, the last of which is R1220's pre-existing file.
       **THE FIRST VERSION OF THIS BLOCK PUBLISHED `57`, AND A COUNT OF THIS REPORT'S
       OWN `claim` BLOCKS THAT WAS STALE WHEN IT SHIPPED.** The self-referential count
       is dropped rather than corrected: a figure that counts the file it is written in
       goes stale on the next edit to that file, which is CP3 with no way to satisfy it.
```

---

## 3. `floatfea export` — the configured front end over the one producer

**It drives `scripts/export_f4_dynamic_inputs.py` rather than reimplementing it, and that is
the step's one architectural decision.** GI5 step 1's acceptance is that the export
*reproduces the golden*. A second implementation would have to be bit-identical to the
first by luck; driving the engine that produced the golden makes it bit-identical by
construction. And R2 step 0's single recurring defect was one predicate with two readers
diverging — R1221, R1240, R1250, R1256, R1261, each needing the same repair twice — so a
second copy of the solve path is the shape with the worst record in this repository.

```
claim  the size of the implementation a second copy would have to match
cmd    wc -l scripts/export_f4_dynamic_inputs.py scripts/report_joint_reactions.py
out    758  scripts/export_f4_dynamic_inputs.py
       524  scripts/report_joint_reactions.py
      1282  total
rule   the acceptance is bit-exact (Q8), so a second implementation has to agree with the
       first to the last bit of every array.
judge  1282 lines across the two, and the engine's own test coverage is the gate's. A
       second copy would have to be bit-identical by luck; driving the one that produced
       the golden makes it bit-identical by construction.
```

What the command adds is what a script cannot: a validated configuration, the FL2(c)
heading refusal against the dataset's own covered set, and GJ1's locked environment.

```
claim  the command resolves both paths, prints what it resolved, and hands the engine one
       --period per declared case
cmd    python -m floatfea.cli export examples/platform12_export.yaml
out    floatfea export: platform12_export.yaml
         pinned worktree C:\Users\xlama\OneDrive\Documents\buoy\HSP-runs  (tag
                         floatfea-ref-1, 25de7ce)
         locked env      C:\dev\floatfea\.venv-floatsim\Scripts\python.exe
         heading         [0.0] deg, covered by the BEM dataset
         periods (full)  [10.0, 12.5, 14.0, 15.0, 16.2, 20.0]
rule   GI5 step 1: "`floatfea export` produces the dynamic-inputs file from a FloatSim
       npz" -- read by the locked plan §2d as "from a FloatSim SOLVE", because the npz is
       the OUTPUT and no FloatSim-written npz exists here. GJ4 confirmed the reading by
       opening the step unconditionally and making GJ1's acceptance a solve.
judge  Both paths are resolved by the same table and printed, so a run cannot be
       attributed to the wrong worktree afterwards. §A1 has the full argv.
```

**Two paths, one decision table, and it is now ONE function rather than two copies.**
`hsp_pin.resolve_declared_path` carries the table — declared key, then environment
variable, then default; a source that is **set and wrong refuses** (R1214); a **relative**
value anchors to the repository root and never the cwd (R1219). `worktree()` calls it and
`floatsim_env.venv()` calls it. The three defects R1220 found inside that table in step 0
— R1213, R1214, R1219 — were each *an input accepted and used other than as declared*, and
factoring it is what stops the venv becoming a second implementation for them to recur in.

```
claim  `worktree()`'s behaviour did not change when the table was factored out
cmd    pytest tests/unit/test_hsp_worktree_resolution.py -q -p no:randomly
out    10 passed
rule   R1208's closing condition -- the three DS0 refusals are still seen to fire -- and
       R1220's file is what says the table still behaves.
judge  **AND ONE OF THE TEN CAUGHT THE REFACTOR.** The two refusals differed by one word
       -- "the HSP runs worktree" against "the PINNED HSP runs worktree (tag ...)" -- and
       collapsing them to one label went red on the missing word. That is the test doing
       its job: a refusal's wording is what somebody reads at 2 a.m., and a refactor is
       not a licence to reword it. The function now carries two labels.
```

### GI3(e)'s config key, which did not exist and was named in a docstring anyway

```
claim  no production call site passed `declared`, while the docstring named a config key
       the schema would have refused
cmd    grep -rn "worktree(" --include=*.py floatfea scripts tests | grep -v "def worktree"
       grep -n "worktree_runs" floatfea/run/config.py
out    every production call is `hsp_pin.worktree("runs")` or `("stable")` with no second
       argument; the only sites passing `declared` are in
       `tests/unit/test_hsp_worktree_resolution.py`
       worktree_runs in config.py   -> no match
rule   GI3(e), in its own words: "Make it a config key with an env-var fallback." CW0:
       prose in the source tree is a test, a triple, or deleted.
judge  R2 step 0 built the env-var half and the default. The KEY did not exist, and
       `hsp_pin.worktree`'s docstring named it -- "`declared` (a config key,
       `floatsim.worktree_runs` / `floatsim.worktree_stable`)" -- so the first arm of the
       table was reachable only from `tests/`, under a sentence describing a key nobody
       could write, and `_reject_unknown` would have refused one. GJ1 was about to add a
       second copy of the same false sentence for the venv. **Three optional keys are
       added to the `floatsim:` block** (`worktree_runs`, `worktree_stable`, `venv`),
       which is smaller than a paragraph explaining a dead branch and is what the
       directive asked for. Recorded as SR-78.
```

**And the resolved paths are passed DOWN to the child, which the first version did not do.**
The child resolves both again for itself — `floatsim_env.lock_path()` asks
`hsp_pin.worktree("runs")`, and `report_joint_reactions.HSP_RUNS` is a module-level constant
evaluated at the child's import, before any configuration is read. A config key reached the
parent and nothing else, so a configuration that declared a worktree and set no environment
variable had the child fall through to the default: a refusal on a machine without one,
and on a machine **with** one, a different tree from the one the configuration names. That
second case is FR1's second head and it is silent. Held by
`test_the_RESOLVED_worktree_and_venv_REACH_THE_CHILD` and its inverted sibling.

---

## 4. FL2(c)'s heading refusal, reachable for the first time since R1

`cli.py` carried this sentence for the whole of R1 and it was right: *"hard-coding a covered
set here would be FloatFEA asserting a fact about HSP's datasets that nothing in this
repository can check."* What changed at GJ1 is that FloatFEA now has an interpreter with
`capytaine` and `xarray` in it, so the fact can be **asked for**.

```
claim  the covered set comes from HSP's own reader, and an uncovered heading refuses by
       name before any solve
cmd    sed 's/headings: \[0.0\]/headings: [45.0]/; s/heading: 0.0,/heading: 45.0,/' \
         examples/platform12_export.yaml > /tmp/45.yaml
       python -m floatfea.cli export /tmp/45.yaml
out    floatfea: load_cases.headings asks for [45.0] deg, which the BEM dataset does not
       cover. It carries [0.0] deg. Every missing heading is named above rather than the
       first one, because a reader fixing a configuration needs the whole list; and the
       comparison is exact, because a heading is a declared input -- exporting 44.9 deg
       for a declared 45 would publish an envelope for a sea state nobody asked for.
rule   FL2(c), and the locked plan's step-1 row AS IT STOOD AT THE LOCK: "The heading
       refusal at `cli.py:1279` gets its input and fires." The line number is the plan's
       and is quoted rather than re-derived -- the refusal moved when it was replaced by
       the run, so `cli.py:1279` names something else today.
judge  **IT FIRES, AND THE `[0.0]` IN THAT MESSAGE WAS READ OUT OF THE PINNED `.nc` BY
       `floatsim.hydro.readers.capytaine.read_capytaine`** -- not from a constant here.
       Asked of HSP's own reader rather than of the file, because that reader sorts the
       headings and converts radians to degrees, and a second interpretation of the same
       `.nc` in this repository would be a second reader of one predicate. It also
       confirms §2b of the plan from the dataset's own side: the pinned database is
       single-heading, so R2 is a single-heading loop.
```

**The refusal is TIMED, not just present.**

```
claim  what a heading check costs if it fires after the solve rather than before it
cmd    grep -n "ONE D4 ITERATION" docs/reports/R2/step-0.md
out    :158  **ONE D4 ITERATION IS 26 MINUTES, NOT 74.**   (measured at :150 as
             "--check exit 1, wall 25 min 56 s", six cases, one heading)
rule   GI3(b), measured in step 0 and not re-measured here.
judge  So a heading check that fired after the solve would charge most of an hour for a
       typo, and one that fired after the WRITE would publish a file labelled with a
       heading nobody can produce.
       `test_the_heading_refusal_fires_BEFORE_the_engine_is_invoked` asserts the engine is
       not invoked at all.
```

**And an ABSENT heading key is refused, which is the case §2b of the plan measured.** No
configuration in this repository declared a heading, so GI4 D4's "every heading in the R1
config" was unrepresentable. `refuse_uncovered_headings((), covered)` returns without
raising — correctly, because for `floatfea run` an undeclared set means "do not check" —
so `export` is where the empty set has to be an error rather than a skip.

---

## 5. Two findings this step turned up that are not about `export` itself

### 5a. A GI1 VIOLATION in shipped code: FloatFEA writes into the pinned worktree

GI1 authorises the runs and in the same breath forbids this: *"It is read-only on HSP
source. Every output goes to FloatFEA's own run folder, never into the worktree."*

```
claim  `run_floatsim_design_waves.py` writes its case files INSIDE the pinned worktree
cmd    grep -n "OUT" scripts/run_floatsim_design_waves.py
       git -C <HSP-runs> status --porcelain
out    :59   OUT = STUDY / "floatfea_design_waves"
       :157  OUT.mkdir(parents=True, exist_ok=True)
       :202  path = OUT / f"case_{tag}.csv"
       ?? studies/platform-12buoy/floatfea_design_waves/
rule   GI1: every output goes to FloatFEA's own run folder, never into the worktree.
judge  **A LIVE VIOLATION, AND IT WAS DORMANT UNTIL GI1.** Running FloatSim was banned
       before GI, so the write path never executed under the current rules; GI1 authorises
       the run and forbids the write in the same clause. The script has a DS0 refusal for
       `HSP-stable` and writes freely into `HSP-runs`. Six `case_*.csv` from 27 September
       are sitting in the pinned tree now.
       **It is not a wrong number and it does weaken a provenance claim.** The files are
       UNTRACKED, so `git describe --dirty` still reads `floatfea-ref-1` -- which is what
       `_hsp_tag()` writes into every provenance sidecar. A tree carrying FloatFEA's output
       reports as clean.
       **Step 1 does not reach that path**: the engine solves through
       `report_joint_reactions.solve_one`, in memory, and `EXPORT` is read-only at `:121`
       (`EXPORT.glob("case_*.csv")`). So this is carried to step 2, where the FloatSim
       invocation is the subject and GI1's "own run folder" is part of the design, rather
       than repaired here beside an export that does not use it.
```

### 5b. The `floatsim` import resolves by CALL ORDER, and the locked venv removes the fallback

```
claim  in the system interpreter a bare `import floatsim` lands 121 commits past the pin,
       and the same import with the worktree on `sys.path` first lands on the pin
cmd    python -c "import floatsim; print(floatsim.__file__)"
       python -c "<worktree first>; import floatsim; print(floatsim.__file__)"
       .venv-floatsim/Scripts/python.exe -c "import floatsim"
out    system, bare           -> ...\HSP_code\floatsim\__init__.py
       system, worktree first -> ...\HSP-runs\floatsim\__init__.py
       locked venv, bare      -> ModuleNotFoundError: No module named 'floatsim'
rule   GI1: FloatSim runs "from the pinned HSP worktree (tag floatfea-ref-1)".
judge  The system interpreter carries an EDITABLE INSTALL of `floatsim` pointing at
       `HSP_code`, which `git describe` reads as `floatfea-ref-1-121-g71ed278-dirty`. Its
       `_EditableFinder` sits AFTER `PathFinder` in `sys.meta_path`, so which tree answers
       is a property of call order rather than of any declaration.
```

```
claim  the two trees are not numerically interchangeable on the path this milestone uses
cmd    diff -rq <HSP-runs>/floatsim <HSP_code>/floatsim | grep -v __pycache__
       git -C <HSP_code> log --oneline -1 -- floatsim/hydro/retardation.py
       git -C <HSP_code> merge-base --is-ancestor 9fb5b33 25de7ce
out    9 files differ: bodies/joints.py driver.py hydro/morison.py hydro/retardation.py
         io/deck.py mooring/catenary_analytic.py solver/equilibrium.py solver/newmark.py
         waves/kinematics.py
       3 files + 1 directory only in HSP_code; 0 only in HSP-runs
       9fb5b33 2026-08-26 fix: trapezoidal radiation convolution (was rectangular ->
         inflated damping)
       merge-base --is-ancestor  ->  FALSE (the pin PREDATES the fix)
rule   the npz path imports `RadiationConvolution` directly
       (`report_joint_reactions.py:294`, `export_f4_dynamic_inputs.py:228`,
       `scripts/measure/g41_dynamic.py:256`).
judge  Nine differing source files, one of them a first-order-in-`dt` change to radiation
       damping that the pin does not carry. **The first figure I wrote here was "eleven",
       from reading the diff rather than counting it**: 9 differ, 3 are additions and
       `validation/cases` is a directory.
       **NO PUBLISHED NUMBER CAME FROM THE WRONG TREE.** The committed provenance reads
       `floatfea-ref-1  (HSP-runs)`, and in every real run the solve imports first --
       `solve_one` inserts the worktree at `sys.path[0]` before its first `floatsim`
       import, and `_hsp_tag()` runs at `main()` AFTER the cases. A guarantee that holds by
       call order is FR1's second head, so step 1 makes it a refusal
       (`floatsim_env.refuse_unless_declared_worktree`, called from `solve_one` so every
       caller reaches it) and the locked venv removes the second tree entirely.
```

---

## 6. What else moved, each with its reason

* **`floatfea/floatsim_env.py`** (new) — GJ1's three clauses: resolve the venv, refuse
  unless this interpreter satisfies every pin in the lock, record the path and the lock's
  `sha256`. 23 rows in `tests/unit/test_floatsim_env.py`, run in BOTH environments because
  one assertion in the first draft depended on which one ran it.
* **`hsp_pin.resolve_declared_path`** — the decision table, factored once rather than
  copied for the venv. §3 has the measurement.
* **`determinism.CANONICAL_CORETYPE`** — `"Haswell"` had two readers (`ci.yml` and
  `scripts/regen_figures.py`) and this step needed a third, so the Python side is
  single-sourced. `tests/test_ci_canonical_environment.py` holds `ci.yml` against
  `docs/milestones/F2.md`; **nothing holds this constant against either**, and closing that
  needs an assertion, which is new apparatus under the freeze GI2 carries from GA1. Ledger
  row, stated in the docstring.
* **`docs/USER_GUIDE.md` §5** — the `floatfea export` subsection quoted the old refusal and
  said "today it refuses". It is rewritten, with both surviving refusals' output pasted from
  a real run, and SR-41's ledger row is closed by the string's removal rather than by a
  decision (SR-77).
* **`examples/platform12_export.yaml`** (new) — the placeholder with one block changed, held
  to it by `tests/regression/test_export_config_matches_the_placeholder.py` so the two
  cannot drift. The export must reproduce a file produced at the placeholder's inputs, so a
  difference in any block the solve reads would make that comparison a coincidence.
* **`docs/milestones/R2.md` §2d** — marked superseded (BP0): its `cmd` no longer prints what
  its `out` records, because step 1 replaced the refusal it measured.
* **`scripts/export_f4_dynamic_inputs.py`'s bit-exact refusal** — it printed a count of
  differing arrays and nothing a reader could act on. It now names the two conditions the
  comparison is sensitive to and **whether the file it compared against records them**;
  the committed sidecar predates R1225(ii)'s block, so it records neither, and that is
  printed rather than left to be discovered. Extracted into `sensitivity_note()` so it can
  be tested: the branch it lives in costs 25 minutes of FloatSim to reach, so twenty-five
  lines of message-building would otherwise have shipped unread.
* **A COMMITTED GOLDEN IS NOT OVERWRITTEN WITHOUT SAYING SO.** The shipped export
  configuration targets the committed location — that is what makes `--check` compare
  against the golden — so leaving `--check` off silently re-baselined
  `data/f4/dynamic_inputs.npz`, the file FQ3 has a live escalation about. The engine now
  refuses when the target is TRACKED, names `--check` for the person who meant to compare
  and `--allow-regenerate` for the person who meant to re-baseline and must then justify
  it in a closure artifact. The question asked is `git ls-files --error-unmatch`, not a
  prefix test on `data/`: a scratch export outside the repository and a new destination
  inside it are both untracked and both ordinary. Three rows, one per direction.
  **`floatfea export` does not expose `--allow-regenerate`**, so the user-facing command
  cannot re-baseline a committed file at all; a deliberate regeneration goes through the
  engine directly and is visible as such in a shell history. That is the right default
  and it costs step 2 nothing, because a run writes into its own untracked run folder.
* **AND A THIRD, FOUND BY READING THE MEASUREMENT'S OWN LOG.** `_cmd_export`'s banner —
  which worktree, which interpreter, which heading — was printed without `flush=True`.
  Python line-buffers to a terminal and BLOCK-buffers to a file, so with the output
  redirected, which is how a run this long is actually taken, the parent's six lines sat
  in a buffer until the process exited while the child's case headers appeared at once.
  A reader watching the log saw a solve under way and nothing saying what it was solving
  against. The engine's own prints already carried `flush=True`; the command's did not.
* **A SECOND DEFECT THIS STEP INTRODUCED, WITH A MEASURED CONSEQUENCE.**
  `tests/unit/test_cli_export_refusals.py` writes its scratch configurations into
  `examples/` — it has to, because a run configuration's relative paths resolve against
  its own directory — and its cleanup fixture globbed `tmp_*.yaml`. `examples/` is a
  tracked, shared directory, so the sweep deleted **two scratch configurations a
  25-minute measurement was running against at the time**, and nothing said why: the file
  was simply absent when the second command looked for it. A fixture that cleans up by
  PATTERN cleans up by guess. It now records what it wrote and removes exactly that,
  which is the same distinction `_is_tracked` draws in the engine. The proof is that
  `tmp_run_exported.yaml`, which belongs to the measurement and not to the tests,
  survives a full run of the file, and a decoy with a matching name is now a test row of
  its own.
* **A DEFECT THIS STEP INTRODUCED AND THIS STEP FIXED.** `--out` made the export's
  destination configurable, and the provenance's `npz.path` was a literal
  `"data/f4/dynamic_inputs.npz"` — true for as long as that was the only place the script
  could write. Every export outside `data/f4` would have shipped a sidecar naming a file
  it is not beside, which is FR1's second head inside the provenance itself. It now
  records the path it wrote to: repository-relative under the root, so the committed
  file's own field does not move, absolute outside it. Two rows in
  `tests/unit/test_export_sensitivity_note.py`, one per direction. **Found by reading my
  own diff for what the `--out` flag reaches, rather than by a test**, which is why it is
  listed here as a defect and not as a feature.
* **`docs/directives/GJ.md`** — GJ recorded verbatim under FP0, first commit of the turn,
  with `GH.md` and `GI.md` backfilled into `docs/directives/README.md`: both existed, both
  were cited as the governing rule, and neither had a provenance row.
* **`docs/digests/2026-11-18.md`** — the day's digest (GA4), one screen.

```
claim  what this step added to the suite, and the self-rulings it recorded
cmd    .venv/Scripts/python.exe -m pytest <the five files below> --collect-only -q |
         grep -c "::"           # the interpreter NAMED, which is R1282
       grep -c "^\*\*SR-" docs/directives/FZ.md
out    tests/unit/test_floatsim_env.py                             23
       tests/unit/test_cli_export_refusals.py                      28
       tests/regression/test_export_config_matches_the_placeholder  5
       tests/unit/test_export_sensitivity_note.py                  10
       tests/unit/test_hsp_worktree_resolution.py (pre-existing)   10
       lines matching `**SR-` in FZ.md                             82
                      -- MORE THAN THE NUMBER OF SR IDS: SR-70 carries two headings,
                         one for the ruling and one recording that GF3 (b) closed it.
                         The highest id is SR-78. The first version of this line
                         published `78` as the COUNT, which is the id
rule   FZ: every self-ruling is recorded as `SR-<n>` with the question, the rule applied
       and the reason.
judge  **66 new rows, and the figures above that moved are R1274's and R1286's.**
       Revision 1 published `16`, `4`, `9` and a total of `52`; revision 2's commits added
       ten refusal rows and the regression companion, revision 3's added two more for
       R1284, and the `9` was ten when it was published. **This is CP3's rule biting a table in a report rather than in a
       tolerance comment**: the counts were taken before the commits that changed them,
       and nothing re-takes a measurement when the thing underneath it moves. Re-taken
       here with the interpreter named -- `.venv/Scripts/python.exe` -- which is R1282's
       other half.
       Four self-rulings were taken and recorded: SR-75 (the lock's editable
       line is not installed), SR-76 (the environment check refuses rather than
       re-execs), SR-77 (SR-41 is closed by GJ4 rather than by a decision) and SR-78
       (GI3(e)'s config key is built rather than ledgered, because its absence made a
       shipped docstring false). The `sha256` the provenance now carries is GJ1's own
       wording and is measured in §1.
```

---

## 7. Carried

*The newest verdict is step 0's, and `docs/closure/R2-step0.md` § "Carried out of step 0"
is the list it routed, because EK3 sealed the report and the artifact is where a closed
step's list lives (R1250). Every row of that table is answered here.*

| item | state | where |
|---|---|---|
| **R1243** | **ANSWERED — §8** | the chaining is stopped in BOTH jobs, the ladder guard asserts it rather than a proxy for it, and `scripts/ci_section.py` names skipped STEPS. Carried in as blocking by GJ4, and this step's only carried blocking item |
| **R1223, R1225** | **open, escalated, and the escalation has MOVED** | §1. GJ1 answered the previous form by restoring the lock. The lock is restored, and the golden regenerates only at numpy `2.4.0` with the threads unpinned — not under the lock, and not under the pins `floatfea export` applies. The ruling is open again, with the cause now known exactly and three costed options. **R1225's own published diagnosis is corrected in the source tree in this step** |
| R1232 | open | the write run, not this step. **`floatfea export` does hold it for the CHILD** — `_child_env()` assigns all five of `determinism.THREAD_ENV` before the engine starts, which is above any numpy import in that process — so the parent's limitation does not reach the solve |
| R1248 | open | step 2. `scripts/export_buoy_centers_ref.py` checks the stable tree's NAME and never its TAG. Untouched here; the export path does not use that script |
| CZ1 (ii)'s owed `pytest -q` at `5901738` | **STILL OWED — §A3** | attempted twice and stopped twice, both times because it was a third full-suite run competing with work on step 1's own gate. §A3 records what it cost and what it did establish. It goes in **step 1's closure commit**, with nothing else running |
| `docs/reports/R2/step-0.md:1616`, `:1629` | **later** — declare-only under EK3 | both sites are inside a report sealed at its final verdict, so **no change** here is the one form of answer still available; the correction itself lives in `docs/closure/R2-step0.md` |
| everything else | **later** | step 0's closure routed it to a later step or to the ledger, and this step did not reach it. The generated table below is the per-item record |

**THE TABLE BELOW IS GENERATED AND THE ONE ABOVE IS NOT.** `scripts/carried_table.py`
reads the verdict's own headings and `docs/reports/R2/step-1-answers.json`'s pointers, so
it cannot attach a status to the wrong id — which is how three hand-written rows once
shifted by one and the item that had gone unanswered for three rounds fell off the end.
The table above is the discussion; the one below is the record.

<!-- generated: scripts/carried_table.py -->

| item | status | the verdict's own subject |
|---|---|---|
| R835 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1212 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1217 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1218 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1222 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1223 | **open** — §1 | no clause this generator can cut -- see the verdict's Carried section |
| R1224 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1225 | **open** — §1 | no clause this generator can cut -- see the verdict's Carried section |
| R1232 | **open** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1234 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1243 | **answered** — §8 | 's repair condition is no longer inflated by one per job. It is a filter |
| R1247 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1248 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1254 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1255 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1263 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1267 | **later** — §11 | no clause this generator can cut -- see the verdict's Carried section |
| R1268 | **answered** — §12b | 's "a wrong tool output") floatfea export READS ONLY T OUT OF EACH DECLARED CASE. THE DECLARED... |
| R1269 | **later** — §13 | THE R1243 GUARD'S NEW ASSERTION IS SATISFIED BY A CONDITION THAT DISABLES THE RUNG: IT TESTS... |
| R1270 | **later** — §13 | THE REFUSAL TO OVERWRITE A COMMITTED GOLDEN FIRES AFTER THE TWENTY-SIX-MINUTE SOLVE -- IN THE... |
| R1271 | **later** — §13 | --check's REFUSAL SAYS "is not committed" WHERE THE QUESTION IT ASKED IS .exists(), SO AN... |
| R1272 | **later** — §13 | CELL H MOVES NUMPY AND SCIPY TOGETHER, SO "PINNING BUYS AGREEMENT ACROSS A NUMPY PATCH RELEASE... |
| R1273 | **later** — §13 | "THE DIFFERENCE DOES NOT REACH A PUBLISHED NUMBER" IS MEASURED ON THE GOVERNING UTILISATION AND... |
| R1274 | **later** — §13 | tests/unit/test_export_sensitivity_note.py IS TEN IDS AND IS PUBLISHED AS NINE, SO "52 new... |
| R1275 | **later** — §13 | THE R1219 REGRESSION TEST SKIPS WHEREVER THE LOCKED VENV IS NOT BUILT -- CI AND EVERY FRESH... |
| R1276 | **answered** — §12a | THE SKIPPED-STEP BLOCK COUNTS POST-RUN HOUSEKEEPING AS A CHECK, SO Â§0 PUBLISHES "3 STEP(S)... |
| R1277 | **later** — §13 | ONE PREDICATE, TWO RULES, SIXTEEN LINES APART: THE TWO-KEY HEADING CHECK COMPARES EXACTLY WHILE... |
| R1278 | **later** — §13 | _child_env's setdefault ON OPENBLAS_CORETYPE IS JUSTIFIED BY A CELL IN WHICH setdefault AND... |
| R1279 | **later** — §13 | Â§A4's U = 1.71167 WAS TAKEN FROM A RUN ON A FILE WITH NO PROVENANCE SIDECAR, WHICH IS A... |
| R1280 | **later** — §13 | Â§9's EG3 TRACE ENUMERATES NINE REDS AND THE TREE HAS TEN. THE TENTH IS test_R756..., WHICH THE... |
| R1281 | **later** — §13 | parse_lock DROPS A LINE IT DOES NOT RECOGNISE, SILENTLY. THE ZERO CASE IS GUARDED AND THE... |
| R1282 | **answered** — §14 | 's "a wrong statement inside a decision item addressed to Xabier") SECTION 14 ASKS XABIER TO... |
| R1283 | **answered** — §15 | the step cannot close while it stands, and it is ONE CHARACTER.) THE CARRIED POINTER FOR R1268... |
| R1284 | **answered** — §12c | _design_wave DISCARDS THE lambda THE ENGINE HANDS IT, SO A DECLARED floatsim.froude_lambda THAT... |
| R1285 | **answered** — §9a | SECTION 9a PUBLISHES EG3 (ii)'s OWED HALF AS MEASURED AND HELD, AND THE MEASUREMENT DOES NOT... |
| R1286 | **answered** — §6 | SECTION 6's "WHAT THIS STEP ADDED TO THE SUITE" TABLE IS STALE AGAINST THIS REVISION'S OWN... |
| R1287 | **answered** — §15 | SECTION 7 DECLINES A REPAIR ON THE GROUND THAT scripts/carried_table.py's TWO CALL PATHS... |

```
claim  every row of the closure artifact's carried table is answered above, and the ids
       this section does NOT name are the ones that table records as already answered
cmd    python - <<'EOF'  # rows and distinct ids in the closure's Carried table,
       ...               # and the ids named in this section
out    closure carried rows        17   -- all 17 answered in the table above
       distinct R ids in them      68
       ids named in this section   54
       the 15 not named            R1206 R1207 R1214 R1227 R1228 R1229 R1230 R1236
                                   R1237 R1238 R1239 R1240 R1245 R1246 R1252
       **THE FIRST VERSION OF THIS BLOCK PUBLISHED 37 AND 31**, measured before the
       table above was finished, and a second parse of the closure file that looked
       right gave 28 rows because it ran past the section into the next table. Both
       figures are re-taken here with the section scoped to its own heading.
rule   `CLAUDE.md` § Step gating: a `Carried` section answering each open item from the
       previous review, or stating "checked, nothing carried".
judge  **FOURTEEN of the 15** are ids the closure's own table marks **answered in step
       0** -- in revisions 1, 2 and 3, or in the closure commit itself. Re-answering them
       here would claim work this step did not do. **The fifteenth is R1239, which is not
       an ITEM of that table at all**: it appears only inside R1243's row, cited as the
       observation R1243 upholds while reverting its repair. Its substance is answered in
       section 8, where the chaining is stopped in the way R1239 said it had to be.
       Every row that routes an item FORWARD is answered above, which is what the 17 rows
       are.
```

**Nothing from step 0 is dropped and one thing is added**: §5a is a GI1 violation found in
this step and carried to step 2 by name.

---

## 8. R1243 — the chaining is stopped, in both jobs

GJ4 carried it in as blocking and the closure artifact set the repair condition: *"stop the
chaining: separate jobs, or `if: always()` per step, with a CI section that names skipped
STEPS."* All three parts are done, and the second one is done in the stricter form.

```
claim  every ladder rung and every lint check now runs on its own condition
cmd    python -c "import yaml; [print(job, s.get('name'), s.get('if')) for ...]"
out    ladder 1..6   if: ${{ !cancelled() && steps.deps.outcome == 'success' }}   (6 of 6)
       ruff, black --check, mypy, unit tests, guards and meta-tests
                     if: ${{ !cancelled() && steps.deps.outcome == 'success' }}   (5 of 5)
       actionlint    if: ${{ !cancelled() }}                              -- see below
       install       id: deps, no condition -- it is what the others depend on
rule   R1243's repair condition, as `docs/closure/R2-step0.md` states it.
judge  **`!cancelled()` RATHER THAN `always()`, AND THE CONDITION NAMES THE INSTALL.**
       `always()` would resurrect steps in a run that was CANCELLED on purpose -- the
       header of `ci.yml` says a superseded run is cancelled so its ladder cannot be read
       as the current one -- and would spend a runner on a result nobody will read. And
       the real dependency is the INSTALL, not the step before: a rung cannot run without
       its dependencies, and a rung's result does not depend on another rung's exit code.
```

```
claim  the guard asserts the un-chaining rather than a proxy for it, and it inverts
cmd    pytest tests/test_ci_determinism_gate.py -q -p no:randomly
       <remove ladder 5's `if:`>  then the same command
out    13 passed
       1 failed -- assert not ['ladder 5 -- independent confirmation']
rule   BP0: when a decision rule changes, every figure citing the old rule is regenerated
       or withdrawn in the same commit.
judge  `test_ladder_6_is_not_gated_behind_a_rung_that_is_red_under_Q8` asserted a
       POSITION, and its docstring said why that was enough: "steps stop at the first
       failure -- so the chain is now the ORDER". After R1243 that sentence is false and
       the position is a proxy for a mechanism that is no longer there. CH3's order is
       kept, because the rungs should still read top-down, and a second assertion now
       carries the property the test is named for. The docstring is rewritten in the same
       commit, which is what BP0 asks and what the figure version of this rule would have
       required.
```

**And the lint job is where the defect was actually measured, which is why it is fixed
too.** CZ1 (iii) exists because a CI-only `mypy` red SKIPPED that job's `unit tests` and
`guards and meta-tests` steps, so *"CI had never run R1's unit tests or guards at all"* —
`constraints-dev.txt`'s own comment says so. R1243's words name the ladder; the mechanism
is the same one, and fixing only the ladder would have left the job whose skipped steps
CZ1 (iii) asks a reader to look for.

**And `actionlint` is NOT gated on the install, which is the same defect one more time.**
It is a container action that reads `.github/workflows/` and needs nothing this job
pip-installs. Gating it on `deps` would let a broken install hide the WORKFLOW lint — one
check hiding another, reintroduced three lines after fixing it. Caught by reading the diff
rather than by a test, and the condition is `!cancelled()` alone.

**The third part, which is the one that makes a skip visible.** `scripts/ci_section.py`
reported skipped JOBS (R1137) and said nothing about skipped STEPS, so a job reported as
`failure` could contain four checks that never ran. It now names them, from the same
`--json jobs` payload the table above already reads.

**Ledger row, stated rather than quietly left:** that block has no test. It reads
`job["steps"]` from a live `gh` payload, so exercising it means either a fixture of that
payload or a run with a skipped step — both new apparatus under the freeze GI2 carries
from GA1, and `ci_section.py` is report apparatus rather than product code. The
distinction I am drawing is deliberate: `sensitivity_note()` is extracted and tested
because it is a refusal a *user* reads, and this is a generator whose output a reviewer
reads beside the run it was generated from. **The first CI section generated after this
commit is where it is seen to work or not**, and under FF0 a failure there is fixed in
the next commit.

---

## 9. The red at this commit, and where its trace comes from

**EG3 state (1): report written, verdict not yet.** The waiver applies only if EVERY red
traces to that cause, and the trace is pasted per id rather than summarised — the
eighty-third verdict is why, because eight planted states were once ruled as one cascade
by class and the eighth was a real defect.

**THE TRACE COMES FROM CI AT THIS COMMIT'S OWN SHA, AND THAT IS FP1's DESIGN RATHER THAN
A SHORTCUT.** FP1 requires the report commit to be pushed before the reviewer is invoked
so the judged commit always has a run, and CE1 requires the report's CI section to be
generated from that run. A local duplicate of CI's `guards and meta-tests` job is not the
same evidence and, measured here, is slower than the job itself: three attempts were
stopped, the last at `4%` after a long run, because several of those guards each spawn a
WHOLE NESTED SUITE in a worktree of their own —
`test_the_report_carries_a_WHOLE_SUITE_count` through `scripts/suite_count.py`, and
`tests/test_ci_ladder_gating.py` through `scripts/run_rung.sh` across ten layouts.

```
claim  what IS measured locally at this commit, and what is not
cmd    pytest tests/unit <the four root guards> <the three workflow guards>
              tests/test_report_numbers_are_sourced.py
              tests/test_plan_matches_tolerances.py
              tests/regression/test_export_config_matches_the_placeholder.py
              tests/regression/test_r1_example_golden.py  -q -p no:randomly
       pytest tests/test_report_carried.py tests/test_report_numbers_are_sourced.py
              -q -p no:randomly
out    the FV1 selection                              1028 passed, 0 failed
       tests/test_report_guard_states.py +
       tests/test_report_carried.py                    12 failed, 618 passed
       tests/verification/rung4/test_f4_g41_dynamic.py  1 failed, 115 passed
       python scripts/check_carried.py                  refuses: `docs/reviews/R2/
                                                        step-1.md ... missing`

       THE TWELVE, EACH BY NAME AND EACH WITH ITS OWN CAUSE:

       test_report_guard_states.py::test_the_guard_survives_the_state[
           baseline ]
           non_numeric_step_suffix ]
           superscript_digit_step_number ]
           draft_suffix_beside_a_step_report ]
           step_number_is_the_empty_string ]
           verdict_amended_after_the_commit_the_report_answers ]
           zero_padded_step_number ]
       test_report_carried.py::test_the_report_carries_a_CI_SECTION
       test_report_carried.py::test_the_reported_CI_counts_are_not_all_zero
       test_report_carried.py::test_the_CI_section_is_about_the_REVIEWED_commit
       test_report_carried.py::test_the_ROUNDS_SECTION_is_the_GENERATORS_and_not_a_
           paragraph
       test_report_carried.py::test_the_guard_reads_the_step_being_worked_on
rule   FV1: the local selection is the modules the diff touches, `tests/unit`, the four
       root guards, and any regression test reading a deliverable the diff regenerates;
       **the whole of `tests/regression` is CI's job at the pushed sha.** EG3 (i): every
       red traces by name. FS1/FT1: the predicate, per id.
judge  **ELEVEN OF THE TWELVE ARE ONE CAUSE: THIS REVISION HAD NO CI SECTION YET.** The
       seven `test_the_guard_survives_the_state` cases each plant a state, run the report
       guards inside it, and assert the guards do not ALL fail -- and the inner failure
       printed in all seven is the same line:
       *"every CI row in step-1.md reports zero passed and zero failed. That is the shape
       without the measurement."* The four `test_report_carried` CI cases are that same
       absence asserted directly.
       **AND THE ABSENCE IS FP1's OWN ORDERING, NOT AN OMISSION.** The CI section is
       generated from the run at the commit the report answers, and that commit is this
       one -- it cannot carry a section about a run that does not exist until it is
       pushed. CE1 made the section mandatory precisely because CI had been red at three
       reviewed commits with no revision saying so; FP1 then fixed the order. **The next
       commit adds it**, touching `docs/reports/**` only, which `ci.yml` ignores, so GC2
       is what gives that commit its evidence: the concluded run at its nearest ancestor,
       which is this commit's own.
       **THE TWELFTH IS THE STEP BOUNDARY.** `test_the_guard_reads_the_step_being_worked_
       on` prints it: *"step 1 has a report and no verdict yet. That is the legitimate
       boundary -- the verdict is written after the report is committed."* EG3 state (1),
       cleared by the verdict. `check_carried`'s refusal is the same boundary.
       **AND ONE RED IS NOT IN THAT LIST AND DOES NOT CLEAR AT THE VERDICT**:
       `test_the_npz_is_NOT_STALE_against_the_code_that_generated_it`, which is §1's
       escalation. It clears when §1 is ruled and not before. It is **not** a boundary
       red and is not claimed as one.
```

**RE-MEASURED AFTER THE CI SECTION LANDED, WHICH IS EG3 (ii)'s OWED HALF TAKEN EARLY.**
The list above was taken at `44597ae`, before the CI section existed. At `4db742d`, with
it committed:

```
claim  the red set once the CI section exists
cmd    pytest tests/test_report_guard_states.py tests/test_report_carried.py
              tests/verification/rung4/test_f4_g41_dynamic.py -q -p no:randomly
       pytest "tests/test_report_guard_states.py::
               test_the_guard_survives_the_state[baseline]" -q   # for its inner message
out    tests/test_report_carried.py                   1 failed, 563 passed
         the one is test_the_guard_reads_the_step_being_worked_on
       tests/test_report_guard_states.py              7 failed  (the same seven)
       tests/verification/rung4/...                   1 failed, 115 passed
       and the INNER failure inside the baseline planted state is now ONE line:
         "step 1 has a report and no verdict yet. That is the legitimate boundary --
          the verdict is written after the report is committed -- and until it lands
          this guard checks step 1, so step 1's carry list is UNCHECKED. Invoke the
          gating-supervisor."
rule   EG3 (i): each `FAILED` id is tested against the predicate individually, never by
       family -- eight planted states were once ruled as one cascade and the eighth was
       a real defect (R629).
judge  **THE ELEVEN CI REDS ARE GONE AND THE EIGHT THAT REMAIN ARE ONE CAUSE: NO VERDICT
       EXISTS YET.** The seven planted states each build a tree and run the report guards
       inside it, and the inner failure each one now reports is that single line -- not
       the CI line it reported before. So they are not seven independent reds and they are
       not being ruled as a family: each was run and each printed the SAME boundary
       message, which is what makes them one cause by measurement rather than by class.
       **And the CI section being committed is what moved them**, which is also the proof
       that they were the CI absence before: the planted trees are built from the
       COMMITTED tree, so they saw a report without the section until `4db742d` existed.
       Running them against the uncommitted edit left all seven red, and that is why this
       block is dated at a commit rather than at an edit.
       **THE NINTH RED IS NOT IN THAT SET AND DOES NOT CLEAR AT THE VERDICT**:
       `test_the_npz_is_NOT_STALE_against_the_code_that_generated_it`, which is §1's
       escalation. It clears when §1 is ruled.
```

**The one thing this section cannot do at this commit, stated rather than left implied.**
EG3 (ii) asks that the verdict commit be measured too — "the report-guard files are run AT
that commit and the counts pasted in the next revision" — and that is the half no verdict
in R2 had measured before step 0. It is owed here as well: the eleven CI reds should be
gone once the next commit adds the section, and the twelfth once the verdict lands. Both
counts go in the next revision, which is where EG3 (ii) puts them.

### 9a. Revision 2's EG3 (ii) half, CORRECTED — and the interpreter named

**TWO THINGS IN THIS SECTION WERE WRONG AND BOTH ARE REPAIRED HERE, NOT EXPLAINED AWAY.**
R1282: the local-runner block below measured one interpreter and did not say which.
R1285: the EG3 (ii) block read a CI job that NEVER RAN and published it as a green.

**THE INTERPRETER, WHICH REVISION 2 OMITTED AND R1282 IS RIGHT ABOUT.** Every command in
revision 2's version of this block read `python` — the system install on this PATH — and
not `C:\dev\floatfea\.venv`, which `docs/closure/R1.md` documents building and installing
the pinned dev set into — the lines are grepped in §14 rather than repeated here.
**The whole of §14 is re-measured against the venv** and the state there
is: `hypothesis` cleared in both interpreters, `h5py` blocked in both, two of FV1's four
root guards red while it is. The commands and the costs are in §14; this block does not
repeat them.

**WHAT REMAINS TRUE OF THE ORIGINAL CLAIM, STATED NARROWLY.** `tests/conftest.py` imports
`hypothesis` at module level, so while that import was blocked EVERY pytest selection died
at collection — including ones using no property-based test. That is the mechanism, and it
is the reason the guards were driven by import instead (below). What was published as a
property of the repository was a property of one interpreter, and §14 carries the
correction together with a dated measurement I cannot re-take.

**AND THE GUARDS WERE MEASURED LOCALLY ANYWAY, BY IMPORTING THEM INSTEAD OF COLLECTING
THEM.** `tests/conftest.py` is what pulls in the blocked library, and a conftest is loaded
by pytest and by nothing else — so the guard modules import cleanly and their test
functions can be called directly over the module's own parametrisation data. This is not a
substitute for a pytest run and it is not claimed as one: it skips fixtures, it skips
collection, and it runs only the modules named.

```
claim  what a direct drive of the report and prose guards reports at this revision
cmd    python - <<'EOF'   # import each module, call each test over its own argvalues
       for m in (tests.test_report_carried, tests.test_report_numbers_are_sourced,
                 tests.test_tree_prose_consistent,
                 tests.regression.test_export_config_matches_the_placeholder):
           call every zero-arg test, plus EXPECTED / SITES / SECTIONS / TRIPLES
       EOF
out    197 passed, 1 failed, 1 skipped
       the ONE is test_the_report_carries_a_WHOLE_SUITE_count
       and before the repairs in this revision it was 25 failed, every one of them a
       real condition of verdict 69: 21 unanswered sites, 3 run-ids outside the
       generated sections, and the missing whole-suite line
rule   FS1/FT1 limb two: a red whose SUBJECT IS THE COMMIT CARRYING IT is a boundary
       red -- and `scripts/suite_count.py` measures a clean worktree AT a commit, so the
       line naming a sha cannot be inside that sha.
judge  **THE ONE RED IS LIMB TWO AND IT IS ALSO BLOCKED BY §14**, which is worth
       separating: it was already a boundary red before the runner died, because
       `suite_count.py` cannot pass in the commit it describes. What §14 adds is that it
       cannot be produced AT ALL until the policy or the pin is settled, because that
       script's measurement is a `pytest` run. So this revision carries no whole-suite
       line and says why, rather than carrying a stale one.
       **AND THE 25 ARE THE ARGUMENT FOR DOING THIS AT ALL.** They were found before the
       commit rather than in CI after it, which is what FV1's local selection exists for;
       the repairs for all 25 are in this revision. Two of them were not bookkeeping:
       R1268's closing condition named
       `tests/regression/test_export_config_matches_the_placeholder.py` as the
       ten-second companion, and driving the guard is what made it visible that the
       companion had not been written. It is written now, with its inverted direction
       measured (§12b).
```

**EG3 (ii) WAS PUBLISHED AS MEASURED AND THE MEASUREMENT DID NOT EXIST. R1285.** Revision 2
wrote *"At `32ec3b4` the guards step is green and the only two reds in the whole run are the
ladder's escalations ... the first time in R2 that has been measured at the verdict's own
sha rather than asserted."* The job it read never ran.

```
claim  what the `lint, unit and guards` job at `32ec3b4` actually did
cmd    gh run list --commit 32ec3b4 --json databaseId --jq '.[0].databaseId' | xargs
         gh run view --json headSha,conclusion,jobs --jq
         '.jobs[] | select(.name=="lint, unit and guards")
          | "JOB: \(.conclusion), \(.steps|length) step(s)",
            (.steps[] | "  \(.number) \(.name) -> \(.conclusion)")'
       # the run id is derived from the sha; §0a is the only place one is written
out    head 32ec3b4 -> failure
       JOB: failure, 1 step(s)
         1 Set up job -> failure
rule   CK2: a job that did not run is an UNAVAILABLE check, not a green -- which this
       report's own §0 states about skipped jobs, two sections above where it got this
       wrong.
judge  **ONE STEP.** The job never checked out, never installed and never ran either
       `unit tests` or `guards and meta-tests`; the runner failed fetching `actionlint`'s
       archive. `gh run view --log-failed` then returns only the ladder's two ids -- and
       that output is INDISTINGUISHABLE from "the guards ran and passed", which is the
       reading revision 2 took. The lesson is CZ1 (iii)'s, one cause over: a check that
       was never reached hides behind a job-level `failure` exactly as a skipped step
       does, and the sentence that caught it is in §0 of this very report.
```

**SO IT IS TAKEN AGAIN, AT A VERDICT COMMIT, IN A CLEAN DETACHED WORKTREE RATHER THAN FROM
A CI JOB.** `4100e28` is verdict 70's own commit; the worktree is checked out at it,
`git status --porcelain` empty, run with the documented venv.

```
claim  the red set at the verdict commit, and what it is after this revision's repairs
cmd    git worktree add --detach <scratch> 4100e28 ; git status --porcelain
       <that worktree> .venv/Scripts/python.exe -m pytest tests/test_report_carried.py
         tests/test_report_guard_states.py -q -p no:randomly
       python scripts/check_carried.py
out    4100e28, clean worktree    9 failed, 284 passed, 1 skipped in 202.33s
         7  test_the_guard_survives_the_state[...]
         1  test_the_report_carries_a_WHOLE_SUITE_count
         1  test_a_carried_row_points_at_a_section_that_discusses_it
       check_carried.py  BEFORE this revision: omits R1282, R1283, R1284, R1285, R1286
                         AFTER:  all 20 findings carried
rule   FS1/FT1: a red that names a finding or a site of the newest verdict, OR whose
       SUBJECT IS THE COMMIT CARRYING IT, is a boundary red. EG3 (i): each id against the
       predicate individually, never by family.
judge  **NINE, NOT TWO, AND THEY HAVE EXACTLY TWO CAUSES.** The ninth is R1283 -- the
       answers file pointed R1268 at `§12`, whose body discusses R1276 -- and the seven
       planted states print that red and the whole-suite red as their INNER failure,
       which is why they are not seven independent causes. The eighth is
       `test_the_report_carries_a_WHOLE_SUITE_count`, FT1 limb two.
       **"CLEARED" AND "CHANGED STATE" ARE DIFFERENT SENTENCES AND REVISION 2 USED THE
       WRONG ONE.** `test_the_guard_reads_the_step_being_worked_on` -- the literal
       state-(1) red -- IS absent from the nine, so it cleared at the verdict as EG3
       says. The seven planted states did not: they moved from "no verdict exists" to "no
       answering report exists", which is state (2), and the sentence "the eight are gone"
       was true of one of them.
       **AND THE REVIEWER'S `53` AND THIS `9` ARE BOTH RIGHT, WHICH IS R861 AGAIN.** It
       measured `53 failed` at `32ec3b4`, where the newest report was revision 1 and
       carried none of R1268-R1281; at `4100e28` revision 2 carries all fourteen, so the
       41 parametrised reds over the verdict's own findings and sites are gone. **The
       baseline is a function of what the reviewer writes**, which is exactly why a fixed
       list of names cannot track it and the predicate does not have to.
       **TWO REDS AT THIS REVISION REACH FT1's LIMB TWO AND ARE NAMED RATHER THAN
       WAIVED.** `test_the_report_carries_a_WHOLE_SUITE_count` -- blocked outright by the
       `h5py` collection interruption, so it is red whether the line is published or
       withheld (§A3a) -- and `test_the_CI_TABLE_agrees_with_gh_FOR_EVERY_ROW`, because no
       run exists for a commit before it is pushed. Everything else in the two report-guard
       files is green at this revision: `342 passed, 2 failed` over
       `test_report_carried.py`, `test_report_numbers_are_sourced.py` and
       `test_tree_prose_consistent.py`, run in the venv.
       **R1280 IS ANSWERED, AND THE CORRECTION IS LARGER THAN THE ROW SAID.** §9's trace
       enumerated nine where the tree had ten. The number is neither at this revision,
       and §0a enumerates every red by name rather than counting them, because R1280's
       defect was a count standing in for a list.
```

---

## 10. Every site the newest verdict names that this diff does not touch

*`test_every_named_site_is_touched_or_declared` gives a deliberate escape hatch — the
report may write `no change` beside the exact site — and its docstring says what it is
for: "FIVE consecutive rounds closed a site-naming condition at some of its sites and
recorded it as answered". Half of an item is not the item.*

```
claim  every site the newest verdict names is either touched by this diff or declared
cmd    python scripts/untouched_sites.py          # the gate's own SITES and TOUCHED
out    29 rows, ALL of them sites this diff does not reach:
         29  the file is untouched
          0  the file is touched and this line number is the old one
rule   tests/test_report_carried.py::test_every_named_site_is_touched_or_declared
judge  **GENERATED, NOT TYPED.** `scripts/untouched_sites.py` imports the guard module
       and reads the SAME `SITES` and `TOUCHED` the gate reads, so this table cannot
       enumerate a different set from the thing it has to satisfy -- which is how the
       first version of that script produced 68 rows against the guard's 87.
       **THE SET IS VERDICT 69's NOW AND IT IS AN ORDER OF MAGNITUDE SMALLER.**
       Revision 1 declared 319 rows against step 0's verdict, of which 100 were the
       shape I had filtered out -- a file this diff touches at a line it does not. This
       revision's generator emits 29 and NONE of them is that shape, because verdict 69
       names a tenth as many sites and the two commits since it touched six of them.
       **AND THE SIX IT TOUCHED ARE NOT IN THIS TABLE, WHICH IS THE POINT OF READING THE
       GUARD'S OWN `TOUCHED`**: `floatfea/cli.py`,
       `scripts/export_f4_dynamic_inputs.py`, `scripts/ci_section.py`,
       `tests/unit/test_cli_export_refusals.py`, `ci_section.py` and
       `tests/regression/test_export_config_matches_the_placeholder.py` were all named
       by a finding and all answered, so they drop out of the generator's set rather
       than being declared `no change` while having changed.
```

<!-- generated: scripts/untouched_sites.py -->

| item | site | what the diff says | why it was left |
|---|---|---|---|
| R1268 | `CLAUDE.md` | the file is untouched | **no change** -- cited as the standing rule the finding rests on, not as a site to edit |
| R1268 | `examples/platform12_export.yaml` | the file is untouched | **no change** -- the shipped configuration already declares the engine's own height, which is why the new refusal admits it; it is HELD there now by the regression row in `fe67675` |
| R1268 | `floatfea/run/config.py` | the file is untouched | **no change** -- `WaveCase`'s three fields and their domain checks were right; the defect was that two of the three had no reader, which is fixed in the command |
| R1268 | `floatfea/run/pipeline.py` | the file is untouched | **no change** -- cited as the PRECEDENT (`froude_lambda` at `:775`, the heading at `:703`), and `uncovered_headings` is reused from it unmodified rather than copied |
| R1268 | `pipeline.py` | the file is untouched | **no change** -- the same file under its bare name; see the row above |
| R1268 | `report_joint_reactions.py` | the file is untouched | **no change** -- it holds `WAVE_HEIGHT_MODEL_M` and `WAVE_HEADING_DEG`, is HSP's, and is read-only under GI1. `design_wave()` reads it; nothing writes to it |
| R1268 | `scripts/export_f4_dynamic_inputs.py` | the file is untouched | **no change** SINCE THE VERDICT, and answered BEFORE it: `design_wave()` and `--design-wave` landed in `1e1adbb` (§12b), which is an ancestor of the commit this table is generated against |
| R1268 | `scripts/export_f4_dynamic_inputs.py:817` | the file is untouched | **no change** at this line number -- the three provenance expressions that were here are now one call to `design_wave()`, so the site moved rather than being left (§12b) |
| R1268 | `scripts/export_f4_dynamic_inputs.py:818` | the file is untouched | **no change** at this line number -- see the row above; the file is touched and these are the pre-repair numbers |
| R1268 | `scripts/export_f4_dynamic_inputs.py:819` | the file is untouched | **no change** at this line number -- see the row above; `:819` is the expression `design_wave()` now owns |
| R1268 | `tests/regression/test_export_config_matches_the_placeholder.py` | the file is untouched | **no change** SINCE THE VERDICT, and answered BEFORE it: the companion the closing condition named is in `fe67675`, with its vacuity control and its inverted direction (§12b) |
| R1268 | `tolerances.py` | the file is untouched | **no change** -- and deliberately: the comparison is exact because `0.484 * 50.0 == 24.2`, so no entry is needed and one would be a fudge factor |
| R1269 | `ci_section.py` | the file is untouched | **no change** -- R1269 is about the ladder guard's assertion, not about this generator; the guard is a ledger row for the closure commit |
| R1269 | `tests/test_ci_determinism_gate.py` | the file is untouched | **no change** -- a ledger row (§13); the weakening mutation it asks for is not written yet |
| R1269 | `tests/test_ci_workflow_is_wellformed.py` | the file is untouched | **no change** -- the same ledger row, the same reason |
| R1270 | `examples/platform12_export.yaml` | the file is untouched | **no change** -- R1270 is about WHEN the tracked-file refusal fires, which is in the engine and not in this file; ledger (§13) |
| R1270 | `scripts/export_f4_dynamic_inputs.py` | the file is untouched | **no change** to the tracked-file check's POSITION -- the file is touched for R1268 and R1270's own condition is untouched; ledger (§13) |
| R1272 | `constraints-dev.txt` | the file is untouched | **no change** -- the two-variable cell is a figure in a report, and no pin moved here. It must not move without a ruling, which §14 now also turns on |
| R1272 | `determinism.py` | the file is untouched | **no change** -- cited for what it says about reduction order; the over-reach is in the report's sentence, not in this file |
| R1273 | `CLAUDE.md` | the file is untouched | **no change** -- cited for BP0, the rule that a figure carries the rule it was measured against |
| R1273 | `docs/digests/2026-11-18.md` | the file is untouched | **no change** -- the digest repeats the over-wide sentence and is corrected in the closure commit together with the report, so the two cannot drift apart |
| R1274 | `test_floatsim_env.py:113` | the file is untouched | **no change** -- the file is right; the figures that describe it were wrong and §6 re-measures them in this revision |
| R1274 | `test_report_numbers_are_sourced.py` | the file is untouched | **no change** -- cited as the guard that catches an unsourced figure, which is the mechanism and not the defect |
| R1274 | `tests/unit/test_export_sensitivity_note.py` | the file is untouched | **no change** -- ten ids published as nine was a report figure; §6 now publishes `10`, measured in the venv |
| R1275 | `tests/unit/test_floatsim_env.py:106` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:107` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:108` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:109` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:110` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:111` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:112` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:113` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1275 | `tests/unit/test_floatsim_env.py:114` | the file is untouched | **no change** -- one line of the block whose test SKIPS where no locked venv is built; the whole block is one ledger row (§13) and is answered as one |
| R1276 | `scripts/ci_section.py` | the file is untouched | **no change** SINCE THE VERDICT, and answered BEFORE it: the `Post ` filter is in `67d2784` (§12a) |
| R1277 | `pipeline.py` | the file is untouched | **no change** -- the closing condition is that the two-key check ASKS `uncovered_headings`; this step adds a third caller of it in `cli.py` and leaves the function alone |
| R1278 | `ci.yml` | the file is untouched | **no change** -- the `setdefault` justification is a sentence in a report; the workflow sets the canonical kernel either way |
| R1281 | `HSP-runs/requirements-lock.txt` | the file is untouched | **no change** -- HSP's file, read-only under GI1. `parse_lock`'s silent drop is FloatFEA's and is a ledger row |
| R1282 | `constraints-dev.txt` | the file is untouched | **no change**, and that is the finding's own point: the `hypothesis` pin did NOT move and did not need to (§14) |
| R1282 | `constraints-dev.txt:71` | the file is untouched | **no change** -- `hypothesis==6.170.0` is still the pin, and it imports in both interpreters now (§14) |
| R1282 | `docs/closure/R1.md` | the file is untouched | **no change** -- cited as the artifact that documents building `.venv`, which is the interpreter revision 2 failed to name |
| R1282 | `scripts/suite_count.py` | the file is untouched | **no change** -- it runs `sys.executable`, so the whole-suite line follows from the same repair; it is apparatus under the freeze and nothing here edits it |
| R1282 | `tests/verification/rung4/test_validator_matrix.py` | the file is untouched | **no change** -- unimportable while `h5py` is blocked. The module is correct and the machine is not; the golden must NOT be regenerated (§14) |
| R1282 | `tests/verification/rung4/test_writer_round_trip.py` | the file is untouched | **no change** -- the second of the two blocked modules; see the row above |
| R1284 | `pipeline.py:775` | the file is untouched | **no change** -- cited as the run-time refusal this revision moves EARLIER rather than replaces; it still refuses there (§12c) |
| R1284 | `pipeline.py:2121` | the file is untouched | **no change** -- the `governing_periods` refusal, which is a second field on R1270's axis and stays a ledger row |
| R1286 | `test_export_sensitivity_note.py` | the file is untouched | **no change** -- the figure describing it is what moved, and §6 carries the re-measurement |
| R1286 | `tests/regression/test_export_config_matches_the_placeholder.py` | the file is untouched | **no change** SINCE THE VERDICT -- the file gained the companion row in `fe67675`, and §6 now publishes `5` rather than `4` |
| R1287 | `docs/reviews/R2/step-0.md` | the file is untouched | **no change** -- a verdict file, which the implementer never writes. Cited as one of the two inputs the withdrawn figures were taken against |
| R1287 | `docs/reviews/R2/step-1.md` | the file is untouched | **no change** -- the same, and for the same reason; the withdrawal is in §7 and the measurement is pasted there |
| R1287 | `scripts/carried_table.py` | the file is untouched | **no change** -- and none is needed: both call paths agree at 37 rows, so the repair the withdrawn sentence declined does not exist (§7) |

---

---

---

## 11. Every carried item, grouped by how step 0's closure routed it

*`test_a_carried_row_points_at_a_section_that_discusses_it` refuses a pointer at the
Carried section itself — "every item is in that table by construction, so the pointer
resolves whatever it says. Point at the section that does the work." This is that section.*

* **open — §1**: `R1223`, `R1225`
* **later — §11**: `R835`, `R1186`, `R1188`, `R1189`, `R1190`, `R1191`, `R1193`, `R1196`, `R1197`, `R1198`, `R1199`, `R1200`, `R1201`, `R1203`, `R1204`, `R1205`, `R1206`, `R1207`, `R1208`, `R1212`, `R1213`, `R1214`, `R1215`, `R1217`, `R1218`, `R1219`, `R1221`, `R1222`, `R1224`, `R1226`, `R1227`, `R1228`, `R1229`, `R1230`, `R1231`, `R1233`, `R1234`, `R1235`, `R1236`, `R1237`, `R1238`, `R1239`, `R1240`, `R1241`, `R1242`, `R1244`, `R1245`, `R1246`, `R1247`, `R1248`, `R1249`, `R1250`, `R1251`, `R1252`, `R1253`, `R1254`, `R1255`, `R1256`, `R1257`, `R1258`, `R1259`, `R1260`, `R1261`, `R1262`, `R1263`, `R1264`, `R1265`, `R1266`, `R1267`
* **open — §11**: `R1232`
* **answered — §8**: `R1243`

### 11a. How the verdict number in the header was derived

```
claim  the newest verdict's number, its sha, and the groups sections 11-15 report
cmd    grep -c "^# Review" docs/reviews/R2/step-1.md docs/reviews/R2/step-0.md
       grep -n "^Reviewed commit:" docs/reviews/R2/step-1.md
       python - <<'EOF'   # every "verdict <n>" the newest ENTRY mentions
       import re; from pathlib import Path
       lines = Path(<the step's verdict file>).read_text(errors="replace").split("
")
       at = [i for i, l in enumerate(lines) if l.startswith("# Review")]
       head = "
".join(lines[at[0] : at[1] if len(at) > 1 else len(lines)])
       print(at, sorted({int(m) for m in re.findall(r"verdict (\d{2})", head)}))
       EOF
       python - <<'EOF'   # the group sizes the pointer file declares
       import json; from collections import Counter
       d = json.load(open("docs/reports/R2/step-1-answers.json", encoding="utf-8"))["answered"]
       print(Counter((v["state"], v["where"]) for v in d.values()), len(d))
       EOF
out    the step's verdict file  2 entries        step-0.md  11 entries
       2:Reviewed commit: 255bffdd0528173000a957c88b09712901d9c519  (the NEWEST, first)
       620:Reviewed commit: e4e233c890d8f023f01f151e8f28d18d35af163e  (verdict 69, below)
       `^# Review` at lines [1, 619]; the newest entry mentions [58, 68, 69]
       groups   later/11 69, open/1 2, open/11 1, answered/8 1, answered/12a 1,
                answered/12b 1, answered/12c 1, later/13 12, answered/6 1,
                answered/7 2, answered/9a 1, answered/14 1        (93 rows)
rule   `tests/test_report_carried.py::test_the_report_names_the_verdict_it_answers`:
       "Without it there is no way to tell a report that predates a verdict from one
       that ignores it."
judge  **THE REVIEWER DOES NOT NUMBER ITS OWN ENTRIES**, so the number is derived rather
       than read. The step's verdict file now carries TWO entries, newest first; the new
       one mentions 69 as the entry it supersedes -- and 68, which 69 itself answered --
       so the highest it names is 69 and this entry is 70. The SLICE matters: the
       needle `^# Review` anchors at column zero, which is 2 occurrences where a plain
       substring count is 5, because three are prose mentions inside the entries.
       **The sha is not derived** -- it is the `Reviewed commit:` line of the newest
       entry, `255bffdd0528173000a957c88b09712901d9c519`, and it is what the header
       pins. **If the number is wrong the sha is still right**, which is the half that
       decides which verdict this report answers.
       **AND THE POINTERS ARE PER-SUBSECTION NOW (R1283).** `12a`, `12b`, `12c`, `9a`:
       a pointer at `12` was accepted by the generator and refused by
       `test_a_carried_row_points_at_a_section_that_discusses_it`, correctly, because
       `12`'s own body discusses R1276 and not R1268.
```

**What each group means, and none of it is a status this step invented.**

* **`later`** — step 0's closure artifact routed the item to a later step or to the
  ledger, and step 1 did not reach it. That is a statement about THIS step's diff, not a
  re-reading of the item: re-deciding the routing here would be a second reader of one
  predicate, which is the shape step 0 paid five rounds for. §7's first table carries the
  routing, taken from the closure artifact.
* **`open` — §1** — `R1223` and `R1225`, the FQ3 escalation. Still open, still Xabier's,
  and **moved**: the cause is measured now and the options are costed. R1225's own
  published diagnosis is corrected in the source tree in this step.
* **`open` — §11** — `R1232` and `R1248`, routed to the write run and to step 2
  respectively. Neither is on `export`'s path.
* **`answered` — §8** — `R1243` alone. GJ4 carried it in as blocking and §8 is the repair,
  in both jobs, with the guard rewritten to assert the un-chaining rather than a position
  that was a proxy for it.
* **`answered` — §12a, §12b, §12c** — `R1276` (FF0, which had to be the next commit after
  the verdict), `R1268` (verdict 69's blocking finding) and `R1284`. The pointers are
  per-subsection because `12`'s own body discusses R1276 and `12b`'s discusses R1268,
  which is R1283.
* **`answered` — §6, §7, §9a, §14** — verdict 70's five answered rows: `R1286` (§6's suite
  table re-measured), `R1283` and `R1287` (§7 — the pointers, and the withdrawal of a
  sentence neither of us could reproduce), `R1285` (§9a — EG3 (ii) re-taken at a verdict
  commit whose guards step is seen to have run) and `R1282` (§14 re-costed).
* **`later` — §13** — verdict 69's twelve ledger rows. `later` and not `open`: they are
  real and each has a closing condition, and CZ0 puts them in the closure commit once
  rather than in a round each.

**The ids this section does NOT name are the ones the generator does not carry**, and
`scripts/check_carried.py` is what says so: it compares the verdict's declared findings
against this report's `Carried` section and exits non-zero on any it cannot find.

```
claim  the carry gate's answer at revision 1 and at this revision
cmd    python scripts/check_carried.py
out    revision 1   "the newest report's Carried section omits R1268, R1269, R1270,
                     R1271, R1272, R1273, R1274, R1275, R1276, R1277, R1278, R1279,
                     R1280, R1281 / verdict declares 14 findings; 0 are carried"
       revision 2   "all 14 findings carried"
rule   the generator is the record and the hand-written table above it is the discussion
       (R1250's shape): a status attached to the wrong id is what this exists to prevent.
judge  Revision 1's refusal was the state-(2) boundary -- a verdict existed and no
       answering report did -- and verdict 69 predicted this exact refusal as the red it
       would create. It is cleared by the `Carried` table above, which is the generator's
       own output and not retyped.
```

## 12. Verdict 69's two repaired findings — R1276 first, then the blocking one

**R1276 IS FIRST BECAUSE FF0 SAYS IT MUST BE.** It is in the gating apparatus, so it is
fixed in the next commit rather than ledgered, and `67d2784` is that commit with nothing
else in it.

### 12a. R1276 (FF0) — the skipped-STEP block counted the runner's own post-run halves

```
claim  what the block counted, and what it counts now
cmd    git show 67d2784 -- scripts/ci_section.py | grep -E "^[-+].*skipped"
       gh run list --commit 1df2298 --json databaseId --jq '.[0].databaseId' | xargs          gh run view --json jobs --jq '.jobs[]|.steps[]|"\(.conclusion) \(.name)"' | sort -u
out    -        if step.get("conclusion") == "skipped"
       +        if step.get("conclusion") == "skipped" and not str(step["name"]).startswith("Post ")
       skipped  Post Run actions/setup-python@v5     <- filtered now
       success  Post Run actions/checkout@v4
       success  Post actionlint
       failure  ladder 4 -- the loads are the loads  <- kept
       failure  ladder 6 -- it stays fixed           <- kept
       failure  guards and meta-tests                <- kept
rule   R1243's repair condition: "a CI section that names skipped STEPS", meaning the
       steps a red one HID. EK2: a guard that fails false is fixed or deleted, never
       extended -- so this is a filter on the domain and not a second check.
judge  The runner appends a post-run half for each `uses:` step, and `setup-python`'s is
       skipped in every job of every run. Counting it inflated the figure that ANSWERS
       R1243 by one per job, permanently. A post step cannot hide a later one, because
       nothing in the workflow runs after it.
       **AND THE FIGURE IT INVALIDATED IS REGENERATED IN THIS REVISION, NOT PROMISED
       (BP0).** §0 published "3 STEP(S) SKIPPED" of which one was housekeeping; §0 above
       is regenerated at this revision's own anchor and carries no skipped-STEP block at
       all, because the only skipped steps in that run were the two post-run halves.
       `grep -rln "STEP(S) SKIPPED" --include=*.md .` found the figure in exactly two
       files: this report, regenerated, and the verdict, which the implementer never
       touches.
       **THE COMMENT CLAIMS NOTHING ABOUT THE TREE (CW0).** The first draft of the fix
       carried a triple asserting that no declared step is named `Post ...`. Its needle
       reads only `.github/workflows/ci.yml`, so registering it under CW0's control rule
       would have meant planting a fake step name in the workflow. The comment states the
       RULE; the measurement is here and in the commit message, which are regenerated and
       dated respectively, where a comment is neither (BI3).
```

### 12b. R1268 (BLOCKING) — the declared sea state was parsed, range-checked, never read

**The silently wrong result it produced, in the verdict's own terms**: a configuration
declaring any admissible height other than the engine's own got a dynamic-inputs file
solved at the engine's design wave, with nothing refusing and the banner not even
printing the height — so every member force, stress and utilisation published from that
file described a smaller sea state than the declaration. Unconservative, and traceable
only by comparing a sidecar field by hand against a file the user wrote.

```
claim  the three refusals this adds, and that each fires BEFORE the solve
cmd    git show 1e1adbb --stat
       git show 1e1adbb -- floatfea/cli.py | grep -c "^+.*raise ConfigError"
       gh run list --commit 1e1adbb --json databaseId --jq '.[0].databaseId' | xargs          gh run view --log 2>/dev/null | grep -E "test_cli_export_refusals"
out    floatfea/cli.py                          +143
       scripts/export_f4_dynamic_inputs.py       +52 -10
       tests/unit/test_cli_export_refusals.py   +203
       3                                        -- one per refusal
       26 passed                                -- CI, lint job, this file's ids
rule   FR1's second head as GJ5(b) narrows it for R2: an input accepted and used other
       than as declared is a wrong tool output.
judge  (a) every declared `H` must equal the engine's height, EXACTLY -- the engine's
       `WAVE_HEIGHT_MODEL_M * LAMBDA` and the shipped declaration are the same double, so
       `==` admits the shipped file and refuses everything else and **no entry in
       `tolerances.py` is needed or wanted**; (b) every declared heading must be the
       engine's heading, through `uncovered_headings` rather than a third comparison, so
       it answers modulo 360 as R872 requires; (c) two cases at one period are refused by
       name rather than silently collapsed.
```

```
claim  ONE READER, which is the shape of the repair rather than a detail of it
cmd    git show 1e1adbb -- scripts/export_f4_dynamic_inputs.py | grep -E "^[+-].*(design_wave|WAVE_HEIGHT_MODEL_M)"
       grep -rn "WAVE_HEIGHT_MODEL_M" --include=*.py floatfea/ scripts/ | grep -v report_joint_reactions
out    +def design_wave() -> dict[str, float]:
       +        "wave_height_full_m": float(rjr.WAVE_HEIGHT_MODEL_M) * float(g41.LAMBDA),
       -            "heading_deg": float(rjr.WAVE_HEADING_DEG),
       -            "wave_height_model_m": float(rjr.WAVE_HEIGHT_MODEL_M),
       -            "wave_height_full_m": float(rjr.WAVE_HEIGHT_MODEL_M) * float(g41.LAMBDA),
       +            **{k: v for k, v in design_wave().items() if k != "lambda"},
       scripts/export_f4_dynamic_inputs.py: design_wave() only
rule   the verdict's closing condition: "the engine's own expression ... taken from there
       rather than copied".
judge  `floatfea/cli.py` cannot import the two constants -- they live in HSP's worktree
       behind the locked interpreter -- so it ASKS, through a new `--design-wave` mode,
       the way `_covered_headings` already asks for the covered set. The provenance writer
       calls the same function, so **what is refused against is what gets recorded**, and
       an edit to any of the three fields moves all three together. A copy in `cli.py`
       would have been a second reader of one predicate, which is the defect shape R2
       step 0 paid five rounds for.
       **AND THE RECORDED SIDECAR IS UNCHANGED BY THE REFACTOR**: `design_wave()` returns
       the three keys in the order the writer emitted them and `lambda` is excluded from
       the unpacking because the writer already carries it a few lines down, so the JSON's
       key order is byte-identical.
```

```
claim  both directions are solved, including the two that WEAKEN the gate (EH4)
cmd    the ten new ids in tests/unit/test_cli_export_refusals.py, by name
out    ENGINE_S_OWN_HEIGHT_PROCEEDS                      weakening -- the control
       360_IS_THE_SAME_DIRECTION_AS_0_AND_PROCEEDS       weakening -- R872's answer
       DECLARED_HEIGHT_THE_ENGINE_WILL_NOT_SOLVE_AT      the finding's own case
       height_refusal_fires_at_the_DOMAIN_EDGES_TOO      H: 0.0 and H: 99.0
       ONE_CASE_OUT_OF_SIX_with_a_wrong_height           the SET, not the first element
       HEADING_..._even_when_BOTH_CONFIG_KEYS_AGREE      the half unreachable by accident
       TWO_CASES_AT_ONE_PERIOD_..._SILENTLY_COLLAPSED    the vanishing declaration
       design_wave_is_ASKED_OF_THE_ENGINE_and_not_carried_here
       a_FAILING_design_wave_query_REFUSES
       an_UNREADABLE_design_wave_ANSWER_refuses_and_shows_what_it_got
rule   EH4: a boundary is solved in BOTH directions, including the two that weaken a
       gate. The verdict asked for it by name: "a configuration at the engine's height
       must still proceed, which is the control the new rows need."
judge  The two weakening rows are the ones that make the refusals a check rather than a
       wall, and `360_IS_THE_SAME_DIRECTION_AS_0` is the one that would have caught an
       exact heading comparison -- which is why `uncovered_headings` was reused instead
       of a third predicate being written. Three of the ten assert `spy.calls == []`, so
       the refusals are TIMED and not merely present: a check that fires after the solve
       costs 26 minutes per typo.
       **SIX EXISTING ROWS GAINED A FIXTURE AND NOT A CHANGE OF MEANING.**
       `engine_wave` substitutes `cli._design_wave` so that `spy.calls[0]` stays THE
       EXPORT INVOCATION in the rows that assert on argv; the query itself is measured
       without the substitution by `test_the_design_wave_is_ASKED_OF_THE_ENGINE...`.
```

**WHAT THIS DOES NOT CHANGE, SAID RATHER THAN LEFT TO BE NOTICED.**
`test_the_npz_is_NOT_STALE_against_the_code_that_generated_it` was red before these two
commits and is red after them, for the same cause: it compares the provenance's recorded
blob shas against the tree, and `scripts/export_f4_dynamic_inputs.py` had already moved
in this step before R1268 touched it. FQ3 forbids the re-baseline that would clear it, §1
is the ruling it waits on, and **no attempt was made to clear it the cheap way** — which
is the eighth consecutive round of declining that repair.

### 12c. R1284 — the fourth comparison was being thrown away four lines above the third

Verdict 70 routed this to the closure commit as a ledger row. It is answered here instead,
for a reason about the closure commit rather than about the finding: a closure commit that
changes a gate is **reviewed** (EQ0), and this revision is the last GJ5(a) allows. Fixing a
refusal in the closure commit would either need a review there or ship a gate change with
nothing measuring it. Done here, the closure commit is prose only.

```
claim  the declared scale is compared before the solve, and the engine's own proceeds
cmd    git diff -- floatfea/cli.py | grep -E "^\+.*(lambda|froude)"
       .venv/Scripts/python.exe -m pytest tests/unit/test_cli_export_refusals.py -q
out    +            "lambda": float(got["lambda"]),
       +    if cfg.floatsim.froude_lambda != wave["lambda"]:
       28 passed in 0.60s                      (26 before, 2 new)
cell   ONE VARIABLE: `froude_lambda: 50.0` → `25.0` in the shipped configuration, nothing
       else, same substitutions, same spy.
       REFUSED, `spy.calls == []`, "floatsim.froude_lambda is 25.0 and the engine scales
       by 50.0 ... a factor of 2.0 on every length and its cube on every force".
       The shipped `50.0` still reaches the engine, exactly once — which is EH4's
       weakening direction and `test_the_ENGINE_S_OWN_SCALE_PROCEEDS`.
rule   `pipeline.py:775`'s refusal, which has always existed and arrives AFTER the solve.
judge  **THE KEY WAS ALREADY IN THE ANSWER.** `design_wave()` returns four keys and
       `_design_wave` built a three-key dict, so the one field of the recorded basis whose
       value the query already hands over was discarded four lines above the comparison
       that was made. Keeping it costs nothing and moves a 26-minute-late refusal to
       before the solve. R1270's row — the tracked-file refusal firing after the solve —
       is the same cost on a different field and stays in the closure list.
```

---

## 13. Verdict 69's twelve ledger rows, for the closure commit

Under CZ0 as FR1 narrows it for R2, none of these can be given the sentence *"here is the
silently wrong result this produces"* — which is the test GJ5(b) added, and the reason
each costs one line here instead of a revision. They are fixed **once, in the closure
commit**, and verdict 69's own item 3 says they are not re-reviewed item by item.

| item | the subject, in one line | closed when |
|---|---|---|
| R1269 | §8's "the guard asserts the un-chaining" over-reaches: the guard tests that each rung's `if:` CONTAINS `cancelled()`, and a condition that DISABLES a rung satisfies it | the guard asserts that no rung gates another, with the weakening mutation measured (EH4) |
| R1270 | the refusal to overwrite a committed golden fires AFTER the twenty-six-minute solve | the tracked-file check moves ahead of the solve |
| R1271 | `--check`'s refusal says "is not committed" where the question it asked is `.exists()` | the message says what was asked |
| R1272 | cell H moves numpy AND scipy together, so "pinning buys agreement across a patch release and not a minor one" rests on a two-variable cell | the cell is re-run with one variable, or the sentence is narrowed to what it measured |
| R1273 | "the difference does not reach a published number" is measured on the governing utilisation and written over 1248 member-force rows and the per-case residual | the two output directories are diffed, which §A4 already had in hand |
| R1274 | `tests/unit/test_export_sensitivity_note.py` is ten ids and was published as nine; "52 new rows" is 53; a `62 passed` line omits the one skip | the three figures are re-measured and re-pasted (CP3) |
| R1275 | the R1219 regression test SKIPS wherever the locked venv is not built, which is CI and every fresh clone | the skip is replaced by a construction the test can make for itself, or the test states what it does not cover |
| R1277 | one predicate, two rules, sixteen lines apart: the two-key heading check compares exactly while the covered-set check beside it is modulo 360 | the two-key check asks `uncovered_headings` in both directions |
| R1278 | `_child_env`'s `setdefault` on `OPENBLAS_CORETYPE` is justified by a cell in which `setdefault` and assignment are the same thing (BG0) | the cell moves the one variable that distinguishes them — an inherited kernel that is NOT canonical |
| R1279 | §A4's `U` was taken from a run on a file with no provenance sidecar | the run is repeated against a file that has one, or the sentence says which file it describes |
| R1280 | §9's trace enumerated nine reds where the tree had ten | **answered in §9a**, where the set is enumerated in full rather than counted |
| R1281 | `parse_lock` drops a line it does not recognise, silently; the zero case is guarded and the dropped-line case is not | an unrecognised line refuses or is reported |

```
claim  the row set is the verdict's own, and nothing has been added or dropped
cmd    grep -oE "^\*\*R1[0-9]{3}\." docs/reviews/R2/step-1.md | tr -d '*.' | sort -u
       python scripts/check_carried.py
out    R1268 R1269 R1270 R1271 R1272 R1273 R1274 R1275 R1276 R1277 R1278 R1279
       R1280 R1281          -- 14 findings
       all 14 findings carried
rule   CZ0 as FR1 narrows it for R2: a finding blocks only if it can cause a silently
       wrong result; everything else is a ledger row fixed once in the closure commit.
judge  Fourteen declared, one blocking, one FF0, twelve here. The subjects are cut from
       the verdict's own headings rather than restated, so a row cannot attach a
       condition to the wrong id -- which is the defect `scripts/carried_table.py` was
       written after, and §7's generated table is the machine-checked half of it.
```

*R1280 is answered above rather than deferred, because the correction was cheap and the
row's own defect was a count standing in for a list — which §0a now carries by name.*
---

## 14. FOR XABIER — one file is still blocked, and revision 2 mis-costed this

**REVISION 2 GOT THIS WRONG AND R1282 IS RIGHT ABOUT WHY.** It published a property of the
repository from a measurement taken with ONE interpreter, and it never named which. Every
command in it read `python`, which on this PATH is the system install at
`C:\Users\xlama\AppData\Local\Programs\Python\Python313` — not
`C:\dev\floatfea\.venv`, which `docs/closure/R1.md:1030` and `:1039` document building and
installing `-c constraints-dev.txt -e ".[dev]"` into. That is the project's own runner and
the section did not measure it.

**AND THE OPTION TABLE WAS MIS-COSTED, WHICH IS THE HALF THAT REACHED A DECISION.** Option
1 was priced as *"the narrowest change — one file, one pinned version"* that *"changes no
measurement"*. It is not one file.

```
claim  the state of both interpreters now, after the hypothesis exception landed
cmd    for P in .venv/Scripts/python.exe python; do
         $P -c "import hypothesis; print(hypothesis.__version__)"
         $P -c "import h5py; print(h5py.__version__)" ; done
out    .venv/Scripts/python.exe  hypothesis -> 6.170.0
       .venv/Scripts/python.exe  h5py       -> ImportError: DLL load failed while
                                              importing h5ac: An Application Control
                                              policy has blocked this file.
       python                    hypothesis -> 6.170.0
       python                    h5py       -> the SAME ImportError
cmd    import every declared dependency and report the ones that fail with
       "Application Control"
out    BLOCKED: h5py only
       imports fine: numpy, scipy, scipy.sparse, scipy.linalg, yaml, hypothesis, pytest,
                     netCDF4, xarray, capytaine, pandas, matplotlib, cftime, pydantic,
                     pydantic_core, ruff, black, mypy, lxml, PIL
cmd    ctypes.CDLL on every .pyd under site-packages/h5py
out    blocked .pyd files: 1    h5ac.cp313-win_amd64.pyd   winerror 4551
cmd    grep -n "py -3.13 -m venv .venv" docs/closure/R1.md
       grep -n "pip install -c constraints-dev.txt" docs/closure/R1.md
out    1030, 1485, 2147   -- the venv the project's own closure artifact documents
                             building, in three separate transcripts
       1039, 1503, 2154   -- and installs `-c constraints-dev.txt -e ".[dev]"` into
rule   GJ1's model for this class: escalate with the exact error, do not substitute a
       version.
judge  **`hypothesis` IS CLEARED, IN BOTH INTERPRETERS, AND NO PIN MOVED.** Option 1 was
       taken and it worked — `constraints-dev.txt:71` is still `hypothesis==6.170.0` and
       no suite count was re-based.
       **`h5py` IS NOT, AND IT IS THE ONLY ONE LEFT.** The enumeration above is of the
       whole declared dependency set, so this is a LIST and not the next item of a
       whack-a-mole. Revision 2's sentence *"`numpy` and `scipy` still import, so the
       policy is not blocking native extensions in general"* was true and was not the
       whole measurement: the third library it would have reached is blocked, and it is
       the one that costs tests.
```

**THE ONE FILE TO ALLOW:**

```
C:\Users\xlama\AppData\Local\Programs\Python\Python313\Lib\site-packages\h5py\h5ac.cp313-win_amd64.pyd
```

**WHAT IT COSTS WHILE IT IS BLOCKED, MEASURED IN THE DOCUMENTED VENV.**

```
claim  the scope of the h5py block, in modules, in recorded ids and in root guards
cmd    .venv/Scripts/python.exe -m pytest tests -q -p no:randomly --collect-only | tail -3
       .venv/Scripts/python.exe -m pytest <the four root guards> -q -p no:randomly
       .venv/Scripts/python.exe -m pytest tests/test_collected_set_golden.py -q |
         grep "no longer collected"
out    4293 tests collected, 2 errors
         ERROR tests/verification/rung4/test_validator_matrix.py
         ERROR tests/verification/rung4/test_writer_round_trip.py
       2 failed, 228 passed in 75.17s
         test_every_recorded_test_is_still_collected[tests]
         test_every_recorded_test_is_still_collected[tests/verification/rung4]
       17 test(s) recorded under `tests` are no longer collected
       17 test(s) recorded under `tests/verification/rung4` are no longer collected
rule   FV1: the local selection is `tests/unit`, the four root guards, the modules the
       diff touches, and any regression test reading a regenerated deliverable.
judge  **TWO OF FV1's FOUR ROOT GUARDS ARE RED WHILE THIS FILE IS BLOCKED**, so the
       selection FV1 names cannot come back green on this machine until it is allowed.
       The reviewer measured the same two and put the cost at 79 of rung 4's 345 ids
       across 17 functions; the guard's own message counts 17 recorded ids, which is the
       same 17 functions counted in the golden's ids rather than in pytest's
       parametrisations. Both figures are of the same two modules.
       **THE GOLDEN MUST NOT BE REGENERATED.** `CLAUDE.md`: *"A test is never deleted to
       get a green build."* The 17 are not deleted, they are unimportable here, and CI
       collects every one of them — so the golden is right and the machine is not. This
       is the one state where that guard's refusal is correct and the repair is outside
       the repository.
```

**THE FOURTH STATE R1282 ASKS FOR, AND THE ONE DISAGREEMENT I AM RECORDING RATHER THAN
ASSERTING.** R1282's cell moved the interpreter and concluded that the venv was never
blocked. **I have a dated measurement that says otherwise and I cannot re-take it**: before
the exception landed, `.venv/Scripts/python.exe -c "import hypothesis"` raised the same
`Application Control` error as `python` did, and `.venv` carries its own copy of the
package — `C:\dev\floatfea\.venv\Lib\site-packages\hypothesis\__init__.py`, not the system
one. So the variable that moved between that measurement and the reviewer's is the POLICY,
not the interpreter, and its cell is confounded by a change neither of us controlled.

**That does not rescue the section and I am not offering it as a defence.** Revision 2 had
that `.venv` measurement in hand and did not put it in; the option table had three rows
where there were at least four states; and option 1's cost line was wrong in the direction
that mattered to the choice. The reviewer is right that a one-interpreter measurement was
published as a property of the repository, and this revision names the interpreter in every
command above. **The disagreement is recorded here because `CLAUDE.md` asks for it to be,
not because anything in the repair depends on which of us is right about the timing.**

**CZ1 (ii)'s owed `pytest -q`** (§A3) is now takeable: the whole suite runs in `.venv`
apart from the two blocked modules. It goes in step 1's closure commit, with the two
`h5py` collection errors named as what they are rather than counted as reds.


---

## 15. Verdict 70's two findings about the pointer table and its generator

**WITHDRAWN (R1287): THE TWO CALL PATHS DO NOT DISAGREE, AND NEITHER FIGURE I PUBLISHED
REPRODUCES.** Revision 1 said the published command emits 72 rows where the guard's direct
call gets 68, and declined a repair on that ground. The reviewer could not reproduce either
number in any configuration and nearly opened an FF0 item for apparatus nothing needs; this
is the withdrawal, with both paths run at the commit that publishes it.

```
claim  the CLI and the direct call produce the same table, row for row
cmd    python scripts/carried_table.py <the newest verdict> \
         docs/reports/R2/step-1-answers.json | grep -c "^| R"
       python -c "import carried_table as ct; ct.table(VERDICT_TEXT, answers)"  # same args
out    CLI path       37
       function path  37
       the two figures the withdrawn sentence published, for the record:
         72 rows from the CLI, 68 from the direct call -- NEITHER reproduces, at
         either verdict file, in any configuration either of us tried
rule   BG0 — a causal sentence carries the cell that isolates it. The withdrawn sentence
       had a cause attached ("reached this time through the two call paths") and no cell.
judge  `main()` is `print(_mark(table(verdict, answers)))` over the identical two
       arguments, so the two paths cannot differ, and the sentence was unfalsifiable in
       the direction it was written. **Both figures were plausibly right when taken** —
       against the verdict that was newest then — and the newest verdict has changed twice
       since, which is CP3's rule reaching a report's prose rather than a tolerance
       comment. Nothing published under it was wrong: the pasted table was the
       generator's output and `test_the_Carried_table_is_what_the_generator_produces` says
       so. What was wrong was the REASON given for declining a repair, and the repair is
       not needed.
```

**AND THE POINTERS ARE PER-SUBSECTION NOW, WHICH IS R1283.** The answers file pointed both
R1268 and R1276 at `§12`, whose own body discusses R1276; `§12b` is where R1268 is
answered. That one imprecision was the inner failure behind nine of CI's guard reds at the
judged commit — the seven planted states print it, and `test_a_carried_row_points_at_a_
section_that_discusses_it` prints it directly. R1276's pointer read green by coincidence
and is now `§12a`.

---

# Appendix

## A1. What the engine is handed

```
claim  the exact argv and the environment the child runs in
cmd    <_covered_headings substituted so no subprocess is spawned; subprocess.run spied>
       python -m floatfea.cli export examples/platform12_export.yaml --check
out    ARGV
         C:\dev\floatfea\.venv-floatsim\Scripts\python.exe
         C:\dev\floatfea\scripts\export_f4_dynamic_inputs.py
         --dt 0.01  --out C:\dev\floatfea\data\f4
         --period 10.0 --period 12.5 --period 14.0 --period 15.0 --period 16.2
         --period 20.0
         --check
       ENV
         OMP_NUM_THREADS          1
         OPENBLAS_NUM_THREADS     1
         MKL_NUM_THREADS          1
         NUMEXPR_NUM_THREADS      1
         VECLIB_MAXIMUM_THREADS   1
         OPENBLAS_CORETYPE        Haswell
         FLOATFEA_HSP_RUNS        C:\Users\xlama\OneDrive\Documents\buoy\HSP-runs
         FLOATFEA_FLOATSIM_VENV   C:\dev\floatfea\.venv-floatsim
rule   GJ1: every FloatSim invocation by FloatFEA uses the locked environment; R1232: the
       thread pins cannot be set below a process's own numpy import.
judge  **THE FIVE THREAD PINS ARE SET FOR THE CHILD, WHICH IS WHERE R1232 SAYS THEY CAN
       BE.** `pin_threads()` cannot work inside a process that has already imported numpy,
       which is why step 0 left the environment recorded rather than held. A child process
       is the one place the pins land before any import, so the solve runs pinned whatever
       the caller's shell did.
       `OPENBLAS_CORETYPE` is `setdefault` and the thread counts are assigned: CI sets the
       kernel deliberately for every job, while an inherited `OMP_NUM_THREADS=8` is not a
       choice anyone made for a bit-exact comparison. Both directions are held by
       `test_an_INHERITED_coretype_is_NOT_overridden`.
```

## A2. What has been eliminated as the cause of §1, and what has not

**Six configurations, one case (`T_full = 10 s`), the same comparison each time.** The
measure is `max|a - b| / max|a|` over `case0/*` against the committed npz. Cells E, F and G
run in a throwaway venv built to hold the older numpy: it is a DIAGNOSTIC
and not a run environment — GJ1's is `.venv-floatsim` — it writes nothing, and it carries
its own `.gitignore`, so git never sees it. Rebuilding it is one `pip install` of the pins
named in the table's own rows.

| cell | numpy / scipy | threads | coretype | exact | differ | `accel` |
|---|---|---|---|---|---|---|
| A | 2.4.4 / 1.17.1 (HSP lock) | pinned 1 | Haswell | 10 | 6 | 8.774756e-14 |
| B | 2.4.4 / 1.17.1 (HSP lock) | pinned 1 | unset | 10 | 6 | 8.774756e-14 |
| E | **2.4.0** / 1.17.1 (the dev set at `cfb76ff`) | pinned 1 | Haswell | 10 | 6 | 8.774756e-14 |
| H | 2.5.4 / 1.18.1 (today's dev pin) | pinned 1 | Haswell | 10 | 6 | **6.367170e-14** |

```
claim  A, B and E agree to every printed digit on all six differing arrays, and H does not
cmd    scratch/one_case_probe.py under each environment
out    A, B, E   accel 8.774756e-14   base 9.938227e-15   contrib 3.028683e-15
                 lam 3.028683e-15     m_xddot 2.150092e-14  resid_control 1.109519e-09
       H         accel 6.367170e-14   base 1.173037e-14   contrib 3.749798e-15
                 lam 3.749798e-15     m_xddot 2.150092e-14  resid_control 1.115298e-09
rule   if a library version or the BLAS kernel were the cause, the magnitudes would move
       when it moved.
judge  **AT A PINNED THREAD COUNT, A NUMPY PATCH RELEASE AND THE BLAS KERNEL DO NOT MOVE
       THE RESULT, AND A MINOR RELEASE DOES.** A, B and E agree across 2.4.0 -> 2.4.4 and
       across two kernel settings; H, at 2.5.4, does not agree with them on four of the
       six. That is weaker than "the libraries are eliminated", which is what the first
       version of this block said on A, B and E alone -- and weaker than "pinning makes it
       version-independent", which is what the SECOND version said, after cell G and
       before cell H. Cell H was run only because three sentences I had already written
       asserted a cell nobody had measured.
       Cell G, unpinned at 2.4.4, differs from cell F, unpinned at 2.4.0, so unpinned the
       patch version moves it too. R1225's comment is half right rather than wrong.
```

```
claim  the inputs, the FloatSim source and FloatFEA's solve path are all unchanged
cmd    git rev-parse cfb76ff:<each file in the provenance's import closure>
       git -C <HSP-runs> status --porcelain ; git describe --tags --dirty
       git diff 006af3e1 7166c5ef          (report_joint_reactions.py)
out    at cfb76ff, ALL THREE of the files the staleness gate now flags matched the
         provenance exactly: report_joint_reactions.py 006af3e1, hsp_pin.py d2e055b9,
         export_f4_dynamic_inputs.py 3127f6ff
       HSP-runs: floatfea-ref-1, clean except one untracked directory (§5a)
       the only change to the solve module since the golden:
         -HSP_RUNS = ROOT.parent / "HSP-runs"
         +HSP_RUNS = hsp_pin.worktree("runs")
       and 10 of 16 arrays per case are bit-identical -- every input and every label
rule   FR1's second head: an input accepted and used other than as declared.
judge  No input moved, no physics moved, and the one code change in the solve path is
       where a directory is looked up. The pinned BEM `.nc` is tracked and clean at the
       tag.
```

**AND THE ONE CONFIGURATION THAT MATCHES THE RECORD IS THE ONE THAT REPRODUCES -- BOTH
HALVES OF IT.** The
green `--check` at `cfb76ff` was taken with the threads **UNPINNED** — step 0's own
ablation says so in those words, and used it to rule the thread count OUT as the cause of
the historical red. That inference was sound about the historical boundary and it is not
about today's: cells A, B and E all PIN the threads, which step 0's own `--check` run did
too, so a second variable had been introduced into a cell meant to have one.

| cell | numpy / scipy | threads | coretype | exact | differ | `accel` |
|---|---|---|---|---|---|---|
| F | **2.4.0** / 1.17.1 | **UNPINNED** | unset | **16** | **0** | **0** |
| G | 2.4.4 / 1.17.1 | UNPINNED | unset | 10 | 6 | 6.652617e-14 |

```
claim  cell F differs from cell E in the thread variables and nothing else
cmd    scratch/probe-F.sh -- the same probe, the same venv as cell E, with the five
       determinism.THREAD_ENV variables and OPENBLAS_CORETYPE unset
out    CONFIG {"OMP_NUM_THREADS": null, "OPENBLAS_NUM_THREADS": null,
                "MKL_NUM_THREADS": null, "NUMEXPR_NUM_THREADS": null,
                "VECLIB_MAXIMUM_THREADS": null, "OPENBLAS_CORETYPE": null}
       RESULT exact=16 differ=0
       WORST 0
       real 5m2.044s
cell   TWO CELLS, ONE VARIABLE EACH, SHARING F.
         E -> F   the five thread counts, numpy held at 2.4.0   ->  6 differ to 0
         F -> G   the numpy patch version, threads held unpinned ->  0 differ to 6
       Same worktree, same deck, same probe and same committed file throughout.
       wall   F  real 5m2.044s      G  real 9m24.007s
rule   `floatfea/determinism.py`: "reduction ORDER varies with thread count, so a
       floating-point sum is not bit-reproducible unless the count is fixed."
judge  **SO THE GOLDEN IS RECOVERABLE AT EXACTLY ONE CONFIGURATION: numpy 2.4.0 WITH THE
       THREAD COUNT UNFIXED.** That is the finding -- not that the file is wrong, and not
       that the libraries simply drifted, but that the configuration it was made at needs
       a YANKED numpy release and the one thread setting this repository's own determinism
       module says is not reproducible. `--check` under `floatfea export` pins, by design,
       so the command cannot reproduce it: §1's option 1 against option 2.
```

**Cell G was nearly abandoned, and it is the cell that changed the conclusion.** It ran
`9m24s` against cell F's `5m02s` on identical work — an unpinned solve on this machine
thrashes, which is step 0's measurement from the other side: pinning makes it *faster*
here. Its shell was stopped in favour of §A4 while the interpreter kept going and wrote its
result. **The version of §1 that existed in between said the libraries were eliminated**,
on A, B and E alone, and cell G refutes it. The lesson is the one step 0 closed on, pointed
back at me: sweep the grid, not the cell — three cells that agree are three cells that
agree, and the one that disagrees was the one left running.


---

## A3. CZ1 (ii)'s owed `pytest -q` at `5901738`, and the whole-suite line

### A3a. The whole-suite line, generated — and it says `0 passed`, which is the h5py block

<!-- generated: scripts/suite_count.py -->

**Whole suite at `c874cc5`: 0 passed, 2 failed, 0 skipped.** **The excluded set: 327 passed, 9 failed, 1 skipped.** Generated by `python scripts/suite_count.py`, run after every other edit to this revision, in a clean worktree at that commit. The first count excludes 337 tests in 3 files parametrised over this report (tests/test_report_carried.py, tests/test_report_numbers_are_sourced.py, tests/test_report_guard_states.py); the second is those same files, run at the same commit. R339: the count of what is excluded is part of the line. R497: so is its result, because a reader cannot otherwise tell a green tree from a green subset.

```
- **failed** `tests.verification.rung4.test_validator_matrix`
- **failed** `tests.verification.rung4.test_writer_round_trip`
- **failed, in the excluded set** `tests.test_report_carried::test_a_carried_row_points_at_a_section_that_discusses_it[R1268->12]`
- **failed, in the excluded set** `tests.test_report_carried::test_the_report_carries_a_WHOLE_SUITE_count`
- **failed, in the excluded set** `tests.test_report_guard_states::test_the_guard_survives_the_state[baseline]`
- **failed, in the excluded set** `tests.test_report_guard_states::test_the_guard_survives_the_state[non_numeric_step_suffix]`
- **failed, in the excluded set** `tests.test_report_guard_states::test_the_guard_survives_the_state[superscript_digit_step_number]`
- **failed, in the excluded set** `tests.test_report_guard_states::test_the_guard_survives_the_state[draft_suffix_beside_a_step_report]`
- **failed, in the excluded set** `tests.test_report_guard_states::test_the_guard_survives_the_state[step_number_is_the_empty_string]`
- **failed, in the excluded set** `tests.test_report_guard_states::test_the_guard_survives_the_state[verdict_amended_after_the_commit_the_report_answers]`
- **failed, in the excluded set** `tests.test_report_guard_states::test_the_guard_survives_the_state[zero_padded_step_number]`
```

**`0 passed, 2 failed` IS NOT A SUITE COUNT AND THE GENERATOR IS NOT WRONG.** `pytest`
interrupts collection on an import error, so the two unimportable `h5py` modules stop the
run before any test executes: the two "failed" are COLLECTION ERRORS and the zero is the
absence of a run, not a green or a red tree. **This is the strongest form of §14's cost** —
while that one file is blocked, the whole-suite line CANNOT be produced on this machine at
all, and `scripts/suite_count.py` runs `sys.executable`, so no choice of interpreter helps.

**AND THE GUARD REFUSES THE LINE, CORRECTLY, WHICH IS THE SHARPEST FORM OF THE COST.**
`test_the_report_carries_a_WHOLE_SUITE_count` asserts `passed > 100` and says why: *"This
suite is an order of magnitude larger than that, so the run behind the line was not the
whole suite."* It is right. So that id is red at this revision whether the line is
published or withheld — it is FT1 limb two either way, because `suite_count.py` measures a
clean worktree AT a commit and the line naming a sha cannot be inside that sha — and while
`h5py` is blocked there is no third option. **It is listed in §9a's trace as a red with its
cause named, not waived.**

The line is published as generated rather than withheld, because R497's rule is that a
reader cannot otherwise tell a green tree from a green subset, and the excluded set's
`327 passed, 9 failed, 1 skipped` is a real measurement of the three report-parametrised
files at `c874cc5`. The nine are the state-(2) boundary set plus the `R1268->12` pointer
this revision repairs — all of which this revision's own commits clear, which is why they
are listed and not summarised.

### A3b. The owed run at `5901738`

The closure artifact routed this here in those words: *"a count taken at `5901738` cannot
be written into `5901738`"*, which is CZ1's own second clause for a closed report. Three
of CZ1 (ii)'s four outputs and the whole of (iii) were measured at that sha in the verdict
file; this is the fourth.

```
claim  the whole suite at 5901738, in a clean worktree AT that commit
cmd    git worktree add --detach <tmp> 5901738
       git -C <tmp> status --porcelain        # expect none
       ( cd <tmp> && python -m pytest -q -p no:randomly )
       git worktree remove --force <tmp>
out    worktree at C:/Users/xlama/AppData/Local/Temp/cz1-owed/tree
       HEAD is now at 5901738 closure: R1249, R1250, and the fifth time one predicate
       had two readers
       5901738c3ace6884bf90a71c318e6c246b640ed8
       dirty files (expect none):            <- none, the worktree is clean at the sha
       ..F.....................................................  [  4%]
       ........................................................  [  6%]
       ........................................................  [  8%]
       .......                                <- STOPPED HERE, by me, at 8%
rule   CZ1 (ii): at the closure commit, tree clean, run and paste `pytest -q`.
judge  **NOT TAKEN, AND IT IS STILL OWED. I am not reporting a partial run as a count.**
       The worktree is clean at the sha and the suite started; it was stopped at 8%
       because it was the third full-suite run competing for this machine with §A4's
       26-minute export and with §9's enumeration, and those two are on step 1's own
       gate while this is a bookkeeping count about a commit three steps back.
       **It was attempted twice.** The first attempt was stopped for the same reason and
       the second was left hung when a process sweep of mine killed its nested child --
       `test_the_report_carries_a_WHOLE_SUITE_count` runs the whole suite AGAIN inside a
       worktree of its own, so a run of the suite at any commit is two nested suites, and
       a filter matching `suite_count` reached the inner one.
       **Where it goes: step 1's closure commit**, taken with nothing else running, under
       CZ1 (ii)'s own procedure. What this block records is that the measurement is owed,
       what it costs, and why it keeps losing to work on the gate -- which is more useful
       to the next reader than a figure from 8% of a suite.
       The one thing it DID establish is printed above and is not nothing: the worktree at
       `5901738` is **clean**, which is CZ1 (ii)'s first condition.
```

---

## A4. GI5 step 1's second half — `floatfea run` on the exported file

The export writes to a **scratch directory**, not to `data/f4`: FQ3 forbids re-baselining
the committed file, and §6 records that the engine now refuses to overwrite a tracked
golden at all. So this is the tool's own output, compared with the golden and then run
through the FE.

```
claim  what `floatfea export` produces, how it differs from the golden, and what
       `floatfea run` makes of it
cmd    python -m floatfea.cli export <the export config, outputs.directory -> scratch>
       sha256 both files; np.array_equal over all 100 arrays
       python -m floatfea.cli run <the placeholder config, npz -> the exported file>
out    export      wall 26 min 39 s, exit 1   <- see the judge, this is a FINDING
       committed   sha256 dea555d933fb9fd088213896f9ad38fd891f71dd8fab1d8381aa47fa577...
       exported    sha256 cd284f5b81925c9bd25be626b19faf2c383a36a5c200bfe95a5a671feb2...
       arrays      exact 64   differ 36   worst 1.109519e-09 on case0/resid_control
       floatfea run on the exported file:
                   governing U = 1.71167 at platform:hub4_arm ROOT
                   (T = 12.5 s, 3.3.2 interaction)
                   1248 member-force rows, 32 checked stations, wall 94.69 s
rule   GI5 step 1: "exporting the reference run reproduces the golden dynamic-inputs
       file, and `floatfea run` on it gives U = 1.71167."
judge  **THE SECOND HALF HOLDS EXACTLY AND THE FIRST DOES NOT, AND THE GAP BETWEEN THEM
       IS THE NUMBER THE DECISION NEEDS.** 64 arrays are bit-identical -- every input and
       every label, 10 per case plus the 4 at the top level -- and 36 differ, which is the
       six solve outputs of each of the six cases. That is cells A/B/E repeated across all
       six cases rather than one.
       **AND THE PUBLISHED GOVERNING UTILISATION DOES NOT MOVE**: same value to six
       figures, same member, same station, same period, same clause. So the difference the
       bit-exact gate refuses on does not reach the number anybody sizes steel against,
       which is what makes §1's option 1 cheap and option 3 unnecessary.
       **THE EXPORT ALSO EXITED 1, AND THAT IS A DEFECT OF MINE THIS MEASUREMENT FOUND.**
       `--out` was added in this step and the npz-written line still read
       `target.relative_to(ROOT)`, which RAISES for a path outside the repository: the
       arrays were written, the traceback came next, and the PROVENANCE was never written.
       `floatfea run` on the result then published *"wave basis: NOT RECORDED by the export
       of this dynamic-inputs file"* in both CSVs and in the report -- correctly, and that
       is FL2's caveat doing its job on a file my own command had left incomplete.
       Repaired, and held by `test_an_OUT_OF_TREE_out_writes_BOTH_files_and_records_the_
       real_path`, which drives the engine's write path with the solve replaced and goes
       red against the old line. **No unit test reached it before**, because the flag's
       other tests stop at the argv the engine is HANDED.
```
