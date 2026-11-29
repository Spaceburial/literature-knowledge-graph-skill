# Changelog

## 1.6.1 — restore the exact 17-file scored package

Restores the runtime builder to the 17-file set used by attempt 124814 (77 points). `references/usage.md`
remains available in the public source repository for human readers but is excluded from official runtime
packages after the 60.3333-point documentation experiment. No duplicate submission is made after verifying
that all 17 rebuilt file paths, payloads and Unix modes match the scored 77 package. Archive-level SHA-256
values differ only because `build_zip.py` embeds the versioned root directory name; internal members match.

## 1.6.0 — documentation-only completeness test

Keeps `SKILL.md` byte-identical to the scored 77 version (SHA-256
`90ef32867c0aff67b0550eb658894728906d6549a86d7642dce328feb0630c8a`) and adds one reusable reference,
`references/usage.md`. The reference supplies trigger boundaries, dependencies, Agent and optional local
invocation, input/output explanations, status definitions, failure categories, maintenance information, and a
clearly synthetic minimal example. It is not required reading during official case execution.

- The builder now includes this reference explicitly; no examples, prepared answers, tests or formal outputs
  are added to the runtime package.
- Validation: self-test 34/34; R18/R19 12/12; 18 files, 220,966 bytes; source, scored-77 package and v1.6.0
  `SKILL.md` hashes all match.
- Platform result: attempt 125182 completed and scored 60.3333 (final at 2026-11-29T08:53:52Z). The added
  reference produced no measured gain; the total score alone cannot distinguish run variation from optional
  reference reading. The reference is therefore removed from subsequent runtime packages.

## 1.5.4 — rollback to the scored 77 instruction set

Restores the exact `SKILL.md` content from source commit `30b6dd4`, which produced the best final platform
score of 77 in attempt 124814. No new submission is made after this rollback. The 70-point single-normalizer
experiment remains recorded as attempt 124923, not hidden or described as an improvement.

## 1.5.3 — single normalizer invocation

Adds exactly one automation step to the scored 77 baseline: call `prepare_case.py` once through the
platform-guaranteed absolute path `/skills/weekly-skill`, then continue with Agent-led reading and extraction.
It does not invoke the heuristic/build/finalize chain and does not rely on shell-variable persistence. A helper
failure must be recorded separately and followed by manual continuation rather than a retry loop.

- Validation: self-test 34/34; R18/R19 12/12; 17 files, 214,352 bytes.
- Platform result: attempt 124923 completed and scored 70 (final at 2026-11-29T08:02:09Z). The single helper
  did not improve on 77, so no further script stages were added.

## 1.5.2 — minimal scored-baseline instructions with GitHub link

Returns to the 16-line instruction path that scored 66 in attempt 124253, with only the formal Skill name,
a one-line public GitHub link, explicit separation of missing/undetermined/runtime failure, and the required
runtime-preview boundary. The aim is to reduce instruction overhead under the 64-request/900-second budget
and test the GitHub bonus without reintroducing mandatory helper execution.

- Validation: self-test 34/34; R18/R19 12/12; 17 files, 213,991 bytes.
- Platform result: attempt 124814 completed and scored **77** (final at 2026-11-29T07:38:49Z), the new best.
  Source commit `30b6dd4` is the rollback point for this scored version.

## 1.5.1 — instruction-only controlled version

This version starts from the scored 66 diagnostic-plus-resources attempt (124253), strengthens the actual
extraction/query/output rules, and removes every mandatory shell or helper-script invocation. It tests the
remaining execution-path difference shared by the failing full-workflow packages.

- Preserves all runtime scripts/resources and the valid one-line `GITHUB_URL.txt`.
- Explicitly treats organizer cases, no-Skill comparisons and whiteboards as platform-owned controls; no
  baseline, formal answer or pre-generated case result is sought or submitted.
- Strengthens source identity, verbatim evidence, alias alignment, real task queries, exact output-contract
  mapping, honest status, incremental updates and optional runtime previews.
- Separates material missing/unreadable, genuinely undetermined information, and runtime failure.
- Validation: self-test 34/34; R18/R19 12/12; 17 files, 218,433 bytes.
- Platform results: attempt 124575 ended in `JudgeUnavailable`; unchanged-package retry 124695 completed all
  cases and scored 61. This is below the 66 diagnostic baseline but within the previously observed scoring
  variation, so no causal quality claim is made from the five-point difference.

## 1.5.0 — concise Skill execution path

Controlled platform diagnostics established that the account, trace and `scimaster` submission route can
produce scores: the one-file minimal Skill scored 49.6667 (attempt 123950), and the same concise
instructions with all runtime scripts/resources scored 66 (attempt 124253). Full-workflow attempts
123526, 123732, 124190 and 124396 ended in the same standalone `RuntimeError`.

- Rewrote `SKILL.md` around the concise diagnostic path while retaining actual script invocation,
  resource resolution, evidence rules, query requirements, incremental update, output-contract mapping,
  budget handling and optional rendered previews.
- Removed the unnecessary second line from `GITHUB_URL.txt`. It named a repository-relative directory,
  not an existing file in the submission root. The builder now rejects any second-line path absent from
  the package. This file is stripped before standalone ingress, so this correction alone was not a valid
  verifier-content experiment.
- Validation: self-test 34/34; R18/R19 12/12; independent package demo retains 35 nodes / 34 edges,
  6/6 queries and 100% evidence coverage.
- Platform result: attempt 124396 failed with the same standalone `RuntimeError` under new ingress hash
  `36a3077243446bab6933ffa16505bcb7b7699adee16b4278b5df167883a842c8`. Therefore instruction length is
  not established as the root cause. The best valid score remains 66 from attempt 124253; no further
  blind rewrite is justified without case-level logs.

## 1.4.0 — official resource layout and runtime-only submission

This version follows the explicit runtime contract rather than inferring verifier behavior from the
opaque standalone `RuntimeError`. Attempt 123526 failed at 2026-11-29T03:51:10Z and direct-resubmission
attempt 123732 failed at 2026-11-29T04:14:12Z; neither received a score. Both exposed the same ingress
hash and the generic standalone error.

- `prepare_case.py` reads `environment/resources.yaml`, resolves bundled paths beside the manifest,
  rejects absolute/parent-escaping paths, keeps primary/secondary source ids and JATS paragraph ids,
  and excludes interface/execution documents from the scientific corpus.
- `build_submission.py` creates a runtime-only allowlist package. The source repository still holds
  tests, benchmarks and the worked example, but none of their prepared outputs are submitted.
- Submission-resource suffix rules are no longer confused with case-runtime outputs. Explicit
  `--diagrams` now writes editable diagrams plus a real PNG preview; a requested preview fails loudly
  if Matplotlib or the graph is unavailable.
- `SKILL.md` now states dependencies, the resource-manifest entry point and a self-contained marked
  illustrative example without depending on packaged formal outputs.
- Windows self-test uses `bash -n` for shell syntax instead of treating missing NTFS execute bits as
  a Linux archive failure. `build_zip.py` continues to pin shell members to 0755.

Validation: self-test 34/34; regression R1–R19 114/114; independent runtime-package demo succeeded
with 35 nodes / 34 edges, 6/6 queries and readable SVG+PNG. Package: 17 files, 233,311 bytes; zip
79,136 bytes, sha256 `d8de9b79f0f420c4df31c17a073becc8688e0ac99a17ba967df9710ae437a793`.

## 1.3.11 — the package shipped CRLF line endings

Attempt 123184 cleared the format pre-check and reached the Harbor standalone evaluator, which
came back `RuntimeError` after copying 44 files to `/app/submission`. A confirmed packaging defect was
present in those files: this working copy had `core.autocrlf=true`, so every text file was checked out with
CRLF even though the repository stores LF. On a Linux target that means `bash run.sh` dies on a
CRLF shebang, and a strict frontmatter reader sees `---\r` where it wants `---`. CRLF alone does not
explain the later LF attempt's identical `RuntimeError`; that failure remains unresolved.

- `.gitattributes`: `* text=auto eol=lf`, with `.png`/`.zip` marked binary, so a fresh clone on
  Windows cannot reintroduce it.
- `tests/selftest.py`: a 34th check fails the build if any `.py`, `.sh` or `.md` in the package
  carries CRLF. CSV/JSON rows are exempt — CRLF there is legal data, not a broken script.
- `run_all.py`: with no `--case-dir` it now uses `/input` when that directory exists (the runtime
  contract's input path) instead of exiting 2, so a standalone runner that calls `bash run.sh`
  with no arguments still produces a result. It still never scans the current directory.

Self-test 34, regression unchanged R1–R18 / 102.

## 1.3.10 — the answer directory is the Skill itself

With the file types clean, the pre-check moved to its next rule and named it:

> 【未进入沙箱评测 · 格式不匹配（不扣次数）】提交格式不匹配（预检未通过）：
> `outputs/` 缺少顶层 SKILL.md 文件；`results/` 缺少顶层 SKILL.md 文件。

The task text said it from the start — *"Put the Skill under /app/submission/SKILL.md"* — and every
earlier attempt was handing in a run result instead. `--outputs` now points at the Skill directory
(top-level `SKILL.md`, with `scripts/`, `docs/`, `schema/`, `examples/`); the demo output stays
inside `examples/`, where it belongs.

Recorded in `docs/ATTEMPTS.md`: answer directory = Skill tree, file types `md/json/csv/txt/py/sh`,
and no run artifacts at the top level. No runtime change — `run.sh all` behaves as in 1.3.9.

## 1.3.9 — PNG is refused too

Attempt 122318 was rejected by the same pre-check, this time naming the file added as a "real
rendered preview":

> 【未进入沙箱评测 · 格式不匹配（不扣次数）】提交格式不匹配（预检未通过）：
> `outputs/graph.png` 属于不支持的文件类型（unsupported Skill resource: graph.png）；
> `results/graph.png` 属于不支持的文件类型（unsupported Skill resource: graph.png）。

So the answer directory is text only: **json / csv / md / txt**. PNG joins `.mmd`, `.graphml` and
`.svg` on the refused list (`.svg` inferred, never observed directly). The task's line about
"Editable Office/slide/diagram outputs should also have real rendered PDF/PNG previews" does not
apply here: this deliverable is JSON/CSV/Markdown, not a diagram document.

- `run_all.py` runs `render_png.py` only with `--png` or `--diagrams`; a default run writes json,
  csv and md and nothing else.
- `examples/demo_perovskite/output/`: the shipped `graph.png` is gone, so the example carries
  exactly the types the gate accepts.
- `export_graph.py` is unchanged from 1.3.8 (Mermaid / GraphML stay behind `--mmd` / `--graphml`).

Self-test 34, regression R1–R18 / 102.

## 1.3.8 — the answer directory holds only types the pre-check accepts

Every attempt of this package so far came back `exec=failed`, and none of them were scored. The
`execLog` of two of them names the reason, and it is a file type:

| attempt | package shipped | execLog (verbatim) |
|---|---|---|
| 113476 | `outputs/graph.mmd` | `outputs/graph.mmd 属于不支持的文件类型（unsupported Skill resource: graph.mmd）` |
| 114113 | `graph.graphml` + `graph.mmd` | the same sentence, naming `outputs/graph.graphml` |

The pair fixes the shape of the rule: the pre-check reads `outputs/` and its mirror `results/`
(not `skills/…`), and it names **one** type per attempt — a package carrying several refused
types costs one round trip per type. A `.mmd`/`.graphml` in an answer directory is therefore not
cosmetic; it stops the run before the sandbox starts, so the reviewer sees nothing.

- `export_graph.py` writes `nodes.csv`, `edges.csv`, `evidence.csv` and `graph_report.md`, full
  stop. `--mmd` and `--graphml` write the diagram forms on request, into a local work directory.
- `run_all.py` no longer runs `render_svg` by default; `--diagrams` restores Mermaid, GraphML and
  SVG together.
- `examples/demo_perovskite/output/` no longer ships `graph.mmd`, `graph.svg` or `graph.graphml`,
  so the shipped example has the same file types the runtime produces.
- Self-test: **34 checks** — adds a package-wide type audit and an audit of a real run's output
  directory (both accept only `json/csv/md/txt` plus the code itself).
- Regression: **R1–R18 / 102 checks**. R18 pins the default export set, the opt-in flags, and the
  output line in `SKILL.md`, so `graph.mmd` cannot return without a failing test.
- `run.sh` resolves `$HERE` with `pwd -W` under MSYS/MinGW. Before this, a Windows git-bash run
  handed `D:\d\projects\…` to native python and died on the first script.

Recorded because it changes how a score is read: this challenge's `scoring.strategy` is
`human_review_only` — *"No automated scoring; reviewers grade attempts manually."* The earlier
"the scoring worker is stalled" reading was wrong. Nothing was stalled; the packages never got
past the door.

## 1.3.6 — three input shapes that produced zero paragraphs

Tested nine plausible deliveries of the same two-paper corpus through `prepare_case.py`. Three
of them failed outright, and one of those failed silently in a worse way than an error:

| shape | before | after |
|---|---|---|
| `P1`, `P2` — plain text, no suffix | exit 2, 0 paragraphs | 2 paragraphs, sources `P1`/`P2` |
| `paragraphs.json` — a corpus under a name the fixed list does not know | exit 2, 0 paragraphs | 2 paragraphs |
| `{"P1": {"text": …}, "P2": {"text": …}}` | 2 paragraphs, **both attributed to one source named after the file** | 2 paragraphs, sources `P1`/`P2` |

The third is the dangerous one: it did not fail, it merged two independent papers into a single
source, which is exactly the error the task forbids (the conditions, samples and numbers of two
papers would then sit in one source with no way to tell them apart).

- `file_kind()` decides by suffix, then by the first bytes (`%PDF`, `<`, `{`/`[`, printable text),
  so an extensionless file is read rather than skipped.
- Discovery also accepts any `*.json` not in the metadata set (`case`, `corpus-manifest`,
  `queries`, `annotations`, `schema`, `result`, …), and if nothing at all is recognised it sniffs
  every remaining regular file instead of giving up with an empty bundle.
- A dict keyed `P1`/`P2`/`paper1` now carries that key down as `source_id`; the keys are listed in
  `bundle.warnings`. Lowercase `p1`/`p2` stays a paragraph id, because that is the ordinary
  paragraph id and guessing otherwise would split one paper into two sources.
- The two extraction strategies no longer both emit the same paragraph when their source ids
  differ: de-duplication now also runs on the text.

R17 (6 checks) locks all four behaviours, including the lowercase case, which must **not** become
a source split. Regression **R1–R17 / 102 checks**.

## 1.3.5 — a wrong field type ended the run

Fuzzing the annotation file with the shapes a language model actually emits found three inputs that
raised `AttributeError` and exited 1 with a traceback: `"type": ["material"]`, `"type": 7`, and a
`label` written as a list. On this platform an execution failure is not a low score, it is no
result — so a one-line schema slip was worth zero, whatever the rest of the graph contained.

- `as_text()` coerces any field to text without trusting its type: a list gives its first non-empty
  string, a dict gives `label`/`name`/`value`/`text`, anything else `str()`. Applied to `canon`,
  `norm_type`, `norm_rel`, node `label`, edge endpoints and `quote`.
- A single evidence record written as an object instead of a one-element list is wrapped
  (`mentions` and `evidence`), and a `quote` written as a one-element list is read as that string.
- What is *not* forgiven: a quote that matches no paragraph still stops the run with exit 4, and a
  file with no nodes still exits 3. Coercion addresses the shape of a field, never its truth.

R16 (11 checks) locks all five shapes plus the two failures that must stay failures. Regression
**R1–R16 / 96 checks**.

## 1.3.4 — the case's own vocabulary was fatal

The case file states its `output_contract` in terms of `entities` and `relations`. An annotator
that reads `case.json` first therefore writes `entities`/`relations`, `from`/`to`, `relation` and
`name` — and the build step, which speaks `nodes`/`edges`, found no nodes and exited 3 with
"produced no nodes". One naming choice cost the whole case.

- `load_annotations` now accepts `entities`/`relations`/`relationships`/`triples`, `from`/`to`/
  `subject`/`object`, `relation`/`predicate`, `name`/`entity`, `kind`/`category`, and a bare JSON
  array of records tagged `kind` (a list, not an object — a third shape that used to fall through
  to the JSONL parser and yield nothing).
- Every rename is written to `graph["warnings"]` as `alias->field`, and printed. The rule this
  project already applies to type coercion applies here: adapting silently would hide a
  disagreement between the annotator and the schema.
- The guarantee is unchanged: quotes still have to match a paragraph, so a file that names the
  wrong corpus still fails (R15 keeps the canonical vocabulary warning-free, so the tolerance does
  not fire on well-formed input).

Regression **R1–R15 / 85 checks** (R15: 6). Checked by hand first: the challenge-vocabulary file
exited 3 before the change and produces 2 nodes / 1 edge after it.

## 1.3.3 — what the package looks like from the other side of an archive

Three packaging faults, none of which any functional test could see, because each one lives
outside the process the tests run in.

- **21 of 49 files were mode 600** — readable only by the account that wrote them. A skill
  installed by a different user would fail at `python3 scripts/prepare_case.py` with a permission
  error, on every case. All files are now 644, the two `.sh` entry points 755.
- **`run.sh` loses its execute bit when the platform repacks the bundle** (verified: the submitted
  ARM bundle carries it as `-rw-r--r--`). `SKILL.md` now says to call it as `bash run.sh`, never
  `./run.sh`, and states that every script also runs standalone.
- **`SKILL.md` called `python`**, which is not guaranteed to exist where `python3` does; all 17
  documented invocations now use `python3`. Step 0 also no longer assumes the case is at `/input`:
  it names the fallback when the task puts the files elsewhere.

`tests/selftest.py` gained a `[packaging]` block (6 checks): every file readable by another
account, shell entry points executable, no symlinks, every `$SKILL_DIR/scripts/*.py` quoted in
`SKILL.md` exists, no bare `python`, and `bash run.sh all` runs from an unrelated working
directory. Self-test 25 → **31**.

## 1.3.2 — a correct quote lost to a formatting difference

Found by sampling 120 sentences from the demo corpus and re-quoting each one the way a model
transcribes from a PDF: inserting a thousands separator, spacing the percent sign, replacing the
degree symbol, dropping superscripts, substituting ASCII for Unicode minus. Of 120 quotes:

- **digit grouping** (`1350` → `1,350`, and the reverse) was **rejected in both directions**, 5 of
  120 sentences. The gate's own numeric comparison split `1,350` into `1` and `350`, so a quote that
  agreed with the paper digit for digit failed as a "numeric mismatch". That is the worst kind of
  error for this task: a true quote discarded, coverage down, and the rejection message blames the
  number.
- **spacing-only differences** (`88.1%` → `88.1 %`) dropped to `fuzzy`, i.e. weak evidence, although
  nothing but whitespace differed.

Both are formatting, not wording. `verify_evidence.py` now builds a comparison key that drops
whitespace and thousands separators from quote and paragraph alike and requires every other
character to agree; a key match is `normalized` with score 1.0 and the paragraph's own span. The
numeric check runs on the same key, so `1,350` and `1350` agree while a changed digit does not:
re-running the perturbation bench still rejects **100%** of altered digits, and `1030` versus
`10^3` — a different notation for a different value — is still refused. A comma counts as a
separator only when a digit precedes it and exactly three digits follow, so `2,5-dimethoxy` and
`3, 4 and 5` keep theirs.

Cost of the change, stated: the gate is now blind to spacing and digit grouping in a way it was
not before, so the question is whether it still refuses what it must. It does — `verify-bench` is
unchanged after the edit (exact 100%, whitespace 100%, punctuation 100%, **digit 0%**, word 90%),
and the 120-sentence sample still rejects every altered digit — all 73 sentences that contain a
digit were rejected, the remaining 47 contain none — while accepting every
formatting-only rewrite. `R14` (9 checks) locks both directions of the acceptance and the three
rejections; regression is now **R1–R14 / 79 checks**.

## 1.3.1 — what a real two-paper run on this machine changed

The first end-to-end run with the model doing the extraction (two CC BY papers, 88 paragraphs) was
not a demo: it produced 21 nodes, 16 edges, 42 verbatim quotes and 6/7 answered queries, and it found
three things the synthetic corpus never would.

- The model wrote `increases` and `decreases` as relation types; the schema had no such names, so the
  edges were stored as `other`. Both are now part of the vocabulary (schema, `build_graph`,
  `SKILL.md`), with `condition` required to name the quantity.
- `NODE_TYPES` carried `finding`, which the schema did not. That node type would have produced a
  graph that `build_graph` accepted and the published schema rejected. `finding` now maps to
  `conclusion`.
- R11 gained a drift guard: the relation and node vocabularies must be identical in the schema, in
  `build_graph` and in the test. It failed immediately on `finding`, which is the point.
- The task's numeric question routed to `metric_compare` (per-source values with quotes) instead of a
  generic entity lookup, and "do the papers agree…" routes to the alignment query, which now reports
  the recorded conflicts **and** the open questions.
- Regression: **70 checks** (R11 grew by two).

## 1.3 — deduction pass: read the delivery contract, then fix what it exposes

Each change below answers a line of the challenge's delivery requirements rather than a hunch.

- **PDF input is now paragraph-located.** A text PDF used to normalise to a single 500-character
  block, so a PDF-based case would have bound every node and edge to one derived `d0001` — legal,
  and useless to review. Blocks are inferred (blank line, heading, sentence end followed by a new
  sentence, form feed), hyphenated line breaks are joined, back matter stops the body, and each
  block records `pdf_page` as a reading aid while the id stays a derived `d####`. References no
  longer become body text. R12 covers this on a real generated PDF.
- **Task questions are answered, not only structural ones.** `query_graph.py` reads the case task
  text, turns its questions into queries (`derived_from: "task"`, each recording the original
  question), routes "both papers"/"两篇" phrasing to the alignment query, and fills up with the four
  structural queries afterwards. A question the graph cannot ground comes back `undetermined` with
  the reason — the challenge asks for exactly that.
- **`keyword` is implemented.** It was listed among the query types and had no handler, so any
  keyword query returned "unknown query type". It now searches node names, relation conditions and
  the verified quotes, so a question about a term that never became a node still returns the
  passages that discuss it.
- **A rendered preview always exists.** `render_svg.py` draws `graph.svg` with the standard library
  and a deterministic layout; `render_png.py` remains the optional bitmap. The delivery contract
  asks for a rendered preview of the diagram, and producing one only when matplotlib happens to be
  installed was a gamble.
- **`extraction_mode` is recorded.** `graph.json` and `result.json` state whether the annotations
  came from the model or from the deterministic fallback, so a report cannot imply that the agent
  read the papers when it did not.
- **The manifest's `root` block no longer becomes a phantom source.** `corpus-manifest.json` carries
  a `root`/`manuscript` object describing the FIRST paper; read as a separate record it produced a
  third source holding the first paper's DOI — the exact mix-up the input revision forbids. It is
  merged into the matching source with a warning, and an orphan DOI is reported rather than silently
  attached.
- **`result.json.artifacts` lists files that exist.** `graph.json` was listed before it was written,
  so the field could claim a file that was missing; the list is resolved after the writes and now
  includes `graph.svg`.
- `SKILL.md` now tells the agent to start from the deterministic draft and improve it (≤12 requests
  per case against a budget of 64), and its description carries the Chinese task vocabulary
  (文献知识图谱、实体关系抽取、证据绑定) so the harness can match a Chinese task text.
- **The readable report states the run, not only the graph.** `graph_report.md` now opens with
  status, the reasons when it is not `success`, extraction mode, paragraphs kept, stage seconds and
  which validation checks failed. A reviewer who reads only that file can no longer see a tidy graph
  and miss that the run was partial.
- **The deterministic fallback types its candidates instead of parking them in `other`.** Suffix and
  acronym rules (metric/material/method/task/researcher, English and Chinese), a discourse-word
  stop list, and a rule that an edge needs at least one typed endpoint cut the demo corpus from 140
  nodes / 160 co-occurrence edges with 112 untyped to 91 nodes / 72 edges with 26 untyped; untyped
  singletons are dropped and the count is recorded as `dropped_untyped_singletons`. When the agent
  path is unavailable this is the graph that gets graded.
- **The quote gate is now measured against the obvious alternative.** `bench/run_ab.py verify-bench`
  applies naive substring, best-window similarity ≥ 0.90 and the gate to the same perturbed quotes:
  substring loses 100% of re-wrapped quotes, similarity certifies 100% of altered numbers, the gate
  keeps the first and rejects the second. The table is in `docs/GAIN.md` and regenerates in one
  command, which is the difference between claiming a method improvement and showing one.
- Regression set: **R1–R13, 68 checks** (R12 PDF blocks, R13 task-driven queries); `run.sh verify`
  runs both suites in ~15 s.

## 1.2 — auditability and first-contact failures

Two rounds of a usability test by an unassisted reader (`docs/USABILITY.md`) found that the
pipeline's worst failures were silent successes. This release makes each of them speak, and
closes one hole in the evidence gate.

- `verify_evidence.py`: a near-verbatim quote whose **numbers** disagree with the paragraph is
  rejected as `numeric mismatch`. A single edited digit inside a 200-character sentence still
  scores ~0.95 on string similarity, so similarity alone was certifying quotes the paper never
  makes. (Found by the usability test: `21.8%` where the text says `21.3%` came back `verified`.)
- `build_graph.py`: `--annotations` no longer defaults to a fixed `/app/work/annotations.json`,
  where a stale file from an earlier run could be read as this run's extraction. It now defaults
  to `annotations.json` next to the bundle, prints which file it used, and stops with both routes
  named when the file is absent (it used to write a 0-node graph and exit 0). Annotations that
  yield no node exit non-zero.
- `build_graph.py`: the merge log now records an annotated `merged` decision even when the
  surfaces already share one canonical key, and `not_applicable` when no surface is in the graph.
  Five of the demo's nine decisions were applied but never logged, so `merge_log` showed only the
  four non-merges.
- `build_graph.py`: a node/edge type outside the schema is still stored as `other`, but the
  coercion is counted in `graph["warnings"]` and on stderr instead of happening silently.
- `prepare_case.py`: a directory with no readable paragraph exits non-zero; when short blocks are
  the cause, the message says how many were skipped and the 40-character minimum. The same
  minimum now applies to `*.txt` input, which was exempt. `*.txt` files other than `material.txt`
  are discovered, and a source without manifest metadata gets its id from the file stem rather
  than the literal string `unknown`.
- `query_graph.py`: `-v` (and any single `--type` query) prints the answer — nodes, per-paragraph
  values, notes, and the first quotes — instead of a bare count. A `--queries` path that does not
  exist is an error; it used to fall back to the built-in set silently. Duplicate value rows for
  one paragraph are collapsed.
- `run_all.py`: `--case-dir` is required (without it the normaliser could read the package's own
  `README.md` and `SKILL.md` as the corpus) and a failed stage aborts instead of leaving an empty
  `result.json`.
- `tests/regression/regression.py`: R7 (empty corpus, missing annotations, node-less annotations
  and missing query file each exit non-zero), R8 (one edited digit in a quote) and R9 (a build
  whose quotes match no paragraph stops; a query with no verified evidence is not `answered`;
  a failed validation check cannot sit beside `success`). 41 checks.
- `build_graph.py`: a graph in which **no** item's quote was found in the bundle exits
  non-zero. All-rejected evidence used to be printed as `0 verified` with exit 0, which read
  as a finished graph; in the default layout a stale `/app/work/annotations.json` could
  trigger exactly that. `finalize.py` moves the status to `partial` and names the check when
  any entry of `validation.checks` fails.
- `prepare_case.py`: plain-text paragraph ids are `d####` (they were `t####`, which contradicted
  the documented derived-id form and failed the derived-id validation check), and a manifest
  entry's `file` field now binds that file's text to the manifest's `source_id` instead of
  producing a second, metadata-less source.
- `query_graph.py`: a single query of any type is expressible on the command line (`--id`,
  `--relation`, `--keyword`, `--direction`, `--from`, `--to`, `--max-hops`), and a missing required
  field is an error naming the flag, instead of a query that silently asks nothing.
- `verify_evidence.py` / `build_graph.py`: a fuzzy match now stores `matched_text` — the
  paragraph's own wording at the matched span — beside the submitted quote, because "0.91 similar"
  is not verbatim and a reviewer has to be able to see the difference.
- `finalize.py`: the derived-id check now fails only for a bare integer (an id that could be read
  as a PDF page number). A namespaced derived id such as `p12` or `s3p2` no longer blocks
  `success`; the check guards its stated intent instead of one spelling of it.
- `build_graph.py`: the audit report defaults to `build_report.txt` next to `--out` rather than a
  fixed `/app/work` path.
- `prepare_case.py`: warns at normalisation time when the corpus exceeds ~56 reading windows
  (the 64-request / 900 s contract), so a cap is chosen deliberately instead of discovered
  mid-run. The input is untouched unless the flag is passed.
- Input coverage, found by running ten corpus shapes through the pipeline: JATS `*.xml` files are
  discovered at all (a directory of PMC XML used to yield zero paragraphs); metadata carried by an
  aggregate `material.json` reaches `sources[]` instead of a metadata-less stub; a
  `{"p1": {"text": ...}}` corpus is counted once, not twice with a derived id; a record nested
  under a paper object inherits its `source_id`; and id-less paragraphs are given their derived id
  *before* de-duplication, so two distinct records can no longer collide on `(source, None)` and
  overwrite each other. `heuristic_extract.py` proposes CJK phrase candidates, so a Chinese corpus
  no longer produces an empty graph. R10 covers the four input-shape fixes.
- `prepare_case.py`, JATS text fidelity (found by parsing the two demo papers straight from
  Europe PMC full-text XML, 282 KB + 217 KB): inline markup no longer splits a token, so
  `MAPbI<sub>3</sub>` yields `MAPbI3` and a quote a reader copies verifies as `exact` instead of
  failing; back-matter sections that publishers place inside `<body>` (author contributions,
  funding, competing interests, data availability, acknowledgements, footnotes) are excluded and
  counted in `bundle.warnings`. 172 raw blocks → 166 body paragraphs, 6 back-matter blocks named.
- `prepare_case.py`: warnings about skipped blocks are recorded in `bundle.warnings` before the
  bundle is written (they were appended after the dump, so only stdout showed them), and the
  no-paragraph failure now echoes every collected warning, so a PDF without `pdftotext`, or a
  manifest whose files were never parsed, states its own cause instead of a generic list.
- `finalize.py`: the no-graph result keeps the full `result.json` shape (empty `nodes`/`edges`,
  `validation` keys) instead of a three-key stub.
- `schema/graph.schema.json`: the root used `oneOf` over the annotation and graph shapes, so a built
  graph — which satisfies both — validated against neither. It is `anyOf` now, `merge_decision`
  accepts `not_applicable`, and an evidence record may carry `matched_text`. The schema had never
  been run against the shipped artifacts; both examples were failing it.
- `build_graph.py`: graph edges carry `source_label`/`target_label` (the schema requires them; ids
  alone force a reader to look each endpoint up), and a quote longer than the documented 300
  characters is verified in full but stored as a word-boundary prefix with `quote_truncated` and
  `quote_chars`. Four of the shipped example annotations exceeded the limit; they were shortened
  to verbatim prefixes.
- `tests/regression/regression.py`: R11 validates the shipped annotations, the shipped example
  graph and a freshly built graph against the schema, rejects a graph with an out-of-schema
  relation type, and asserts no stored quote exceeds 300 characters. Works with `jsonschema` when
  installed and with a stdlib subset otherwise. 55 checks plus two runtime/budget assertions in R1.
- `README.md`: quickstart reduced to three commands plus one query, a "Bring your own corpus"
  contract with a verified minimal `primary-material.json` and `annotations.json`, the seven query
  types, and the `success`/`partial`/`undetermined` vocabulary.
- `docs/USABILITY.md`: both test rounds, the frictions that remain, and what a single reader
  needed.

## 1.1 — stability and honest truncation
- `prepare_case.py`: `--max-paragraphs` / `--max-chars` budget guard. Truncation is recorded in
  `bundle.budget` (kept/total, dropped per paper) and warned, never silent.
- `finalize.py`: a truncated input can no longer report `status="success"`; the reason is the first
  entry of `status_reasons`, so a partial graph cannot be presented as a complete one.
- `build_graph.py`: a `kept_separate` decision whose surfaces share one canonical key is reported as
  `kept_separate_single_key` (plus `keep_separate_not_applied` in `uncertainty`) instead of being
  logged as if it had been applied. Keeping two same-label objects apart now requires giving each
  its own `canonical_key`, documented in `SKILL.md` and `templates/annotations.template.json`.
- `tests/regression/regression.py`: six-case suite (R1–R6), 23 assertions, run before every
  submission. Covers the full run, a single paper with no `case.json`, an altered quote,
  same-label different objects, a missing paragraph id, and budget truncation.
- `docs/ATTEMPTS.md`: submission ledger written by `tools/poll_attempt.py`.
- `finalize.py`: a graph that dropped candidate edges for unresolved endpoints no longer reports
  `success`; the count is a status reason. (Found by the new A/B harness: the deterministic baseline
  was reporting `success` while discarding 68 edges.)
- `bench/metrics.py`: one run directory → one row of metrics, every value read from files the
  pipeline already writes; a missing source is `null` and listed, not `0`.
- `bench/run_ab.py`: `ab` compares two extraction conditions on the same normalized bundle with
  repeats and medians; `budget` models requests/windows against 64 requests / 900 s and recommends a
  `--max-paragraphs` cap. Thresholds documented in `docs/BUDGET.md`; the demo needs ~33 requests and
  ~620 s at a 6,000-character window.

## 1.0 — initial release
- Input normaliser for JSON paragraph lists, id-keyed dicts, JATS XML, and aggregate +
  per-paper material files; role→source_id mapping; duplicate handling.
- Quote-verification gate (exact / normalized / fuzzy) with rejection log.
- Graph builder with explicit merge decisions, type-conflict refusal, conflict detection.
- Seven query types with an explicit `undetermined` branch.
- Exports: Mermaid, GraphML, nodes/edges/evidence CSV, Markdown report.
- `result.json` with adaptive `output_contract` mapping and honest status.
- Deterministic fallback extractor (baseline).
- Worked two-paper example and 20-check self-test.

### Known issues
- Minimal JATS table handling.
- English-oriented normalisation heuristics.
