---
name: literature-knowledge-graph
description: Build an evidence-bound, queryable knowledge graph from a small corpus of research papers (one or more PDFs/JATS/JSON paragraph sets). Extracts typed entities (researcher, material, method, task, metric, conclusion) and directed relations (uses, compares, outperforms, supports, contradicts, measures, evaluated_on, reports, improves, part_of, produces, based_on), binds every node and edge to a source_id + paragraph_id + verbatim quote, aligns aliases across papers, records merge/non-merge decisions and conflicts, answers at least three real queries with evidence, and writes a structured result.json. 文献知识图谱构建：从论文抽取实体与关系、把每条结论绑定回原文段落与逐字引文、处理跨篇别名与同名冲突、保留未报告项与源内冲突、导出可查询可复核的图谱与 result.json。Use when a task asks to turn papers into nodes/edges, to extract entities and relations from papers, to trace claims back to text, to compare or align two papers, to answer questions over a small corpus, or to build/query a literature knowledge graph (文献知识图谱).
---

# Literature knowledge graph construction

## What this skill produces

Given a case directory with papers and a task, it writes:

| Path | Content |
|---|---|
| `/app/work/case_bundle.json` | normalised papers: `sources[]` + `paragraphs[]` + `output_contract` |
| `/app/work/annotations.json` | the extraction (nodes, edges, merge decisions, conflicts) — written by you |
| `/app/work/graph.json` | validated graph: ids, verified evidence, merge log, conflict log, uncertainty |
| `/app/work/queries_result.json` | ≥3 executed queries with evidence |
| `/app/output/result.json` | deliverable: `case_id` + all `output_contract` fields + status/uncertainty |
| `/app/output/graph.json`, `nodes.csv`, `edges.csv`, `evidence.csv`, `graph_report.md` | exports and readable report |
| `/app/output/graph.svg` + `graph.png` | optional editable diagram and its real rendered preview |

The **submitted Skill package** contains only UTF-8 text resources accepted by the platform's
submission pre-check. That restriction does not apply to case-runtime artifacts: `/app/output` may
contain binary PNG/PDF files. If an editable diagram is delivered, also render its PNG or PDF preview
under `/app/output`; do not claim a preview that was not produced. Mermaid, GraphML, SVG and PNG are
opt-in because they are unnecessary for the default JSON/CSV/Markdown deliverable.

All commands below use `$SKILL_DIR` = the directory that contains this `SKILL.md`
(the evaluator installs it at `/skills/weekly-skill`). Set it once per shell:

```bash
export SKILL_DIR="${SKILL_DIR:-/skills/weekly-skill}"   # adjust if installed elsewhere
```

Call the shell entry point as `bash run.sh …`, never `./run.sh`: archive tools (including the
platform's own repack) drop the execute bit, so a copied-out skill directory keeps the file but
not its mode. Every script also runs standalone as `python3 $SKILL_DIR/scripts/<name>.py`.

The skill is **topic-agnostic**. It does not assume any domain label; it reads the actual files.
It never invents a quote, a number, a page, or a DOI.

## Runtime and dependencies

- Python 3.9+ and Bash. JSON, JATS XML, Markdown and plain-text processing use only the Python
  standard library; no network access or package installation is required.
- PDF input requires the declared `pdftotext`/PDF text tool on `PATH` (Poppler), with `pypdf` as an
  already-installed fallback. If neither is available, preserve an honest `partial` result and name
  the unreadable paper; do not invent text or install software silently.
- PNG preview generation requires the preinstalled scientific-Python environment with Matplotlib.
  The default pipeline does not require Matplotlib. An explicitly requested preview must either be
  written or reported as failed.
- If `environment/resources.yaml` is present, it is the resource entry point. Bundled paths are
  relative to its `environment/` directory; preinstalled runtime paths describe the pinned image.
  Use the declared inputs and tools rather than assuming labels or searching unrelated files.

## When to use / not use

Use when the task is: extract entities and relations from papers; bind claims to passages;
align the same concept across two papers; answer questions over a small corpus; audit which
claims are self-reported vs cited.

Do not use for: full-text PDF layout reproduction, figure digitisation, or judging scientific
correctness. It records what the text says and where; it does not adjudicate truth.

---

## Procedure (follow in order)

### Step 0 — Read before acting

0. Locate the case. It is `/input` in the reference layout; if the task names another directory
   (or the files sit somewhere else), use that path — `--case-dir` takes any directory. Do not
   copy inputs into the skill directory. Create `/app/work` and `/app/output` if they are missing
   and writable; otherwise write under the directory the task designates.
1. `ls /input` and read `/input/task.md` in full.
2. Read `/input/case.json`: note `case_id` and every key of `output_contract`. Your `result.json`
   must contain those keys (the script maps them; see Step 5).
3. If `/input/environment/resources.yaml` exists, read it before opening materials. Resolve each
   bundled `path` relative to `/input/environment/`; never follow `..` or an absolute path. Distinguish
   scientific inputs from execution/tool documents. `prepare_case.py` performs this resolution and
   records the selected material files in `case_bundle.json.declared_materials`.
4. Read `corpus-manifest.json` from the case root or the declared environment resources: record each
   paper's `source_id`, `doi`, `title`, `authors`, `license`. **Metadata belongs only to the paper
   that declares it.** Never copy paper A's DOI/title onto paper B.
5. Count the material files. At least two independent papers are expected
   (`primary-material.json`, `secondary-material.json`, optionally an aggregate `material.json`).
   If one is missing or unreadable, say so in `uncertainty` — do not fabricate a second paper.
6. Open enough paragraphs to know the topic, the methods, the metrics and the claims. Read at
   least the abstract, results and conclusions of each paper before extracting.

### Step 1 — Normalise inputs

```bash
python3 $SKILL_DIR/scripts/prepare_case.py --case-dir /input --out /app/work/case_bundle.json
```

This assigns stable ids and flags `id_derived=true` for paragraphs that had no provider id.
Read the printed warnings; they are part of your report.

**Budget guard.** If the material is large enough to threaten the run budget (64 model requests,
900 s), cap it instead of overrunning:

```bash
python3 $SKILL_DIR/scripts/prepare_case.py --case-dir /input --out /app/work/case_bundle.json \
       --max-paragraphs 120 --max-chars 400000
```

The bundle then carries `budget.truncated=true`, the dropped paragraphs per paper, and a warning;
`finalize.py` downgrades the status to `partial` and says so in `status_reasons`. Truncation is
visible, never silent — report the missing text as a limitation.

### Step 2 — Extract (your job, the LLM step)

**Start from a draft, then improve it.** The deterministic extractor already produces a first
annotations file whose quotes are real substrings; editing it costs a fraction of the requests that
writing from scratch does, and it guarantees the file is well formed even if the run is cut short:

```bash
python3 $SKILL_DIR/scripts/heuristic_extract.py --bundle /app/work/case_bundle.json \
       --out /app/work/annotations.json
```

Then read the paragraphs in `case_bundle.json` in windows (by source, then by section) and revise
that file: drop wrong nodes, fix relation types and directions, add the relations the patterns miss,
write the merge/non-merge decisions and the conflicts. Target **≤12 model requests per case**:
1–2 to read the task and the warnings, 3–6 for the paragraph windows, 1–2 to write the file. The
budget is 64 requests, so this leaves a wide margin. Keep `/app/work/annotations.json` valid JSON
after every edit — a half-written file is a failed case, and `run.sh all` falls back to the draft.
The annotated shape (full schema in `schema/graph.schema.json`):

```json
{
  "nodes": [
    {"label": "Spiro-OMeTAD", "type": "material", "aliases": ["spiro-OMeTAD"],
     "mentions": [{"source_id": "P1", "paragraph_id": "d0021",
                   "quote": "FTO/c-TiO2/m-TiO2/perovskite/Spiro-OMeTAD/Au", "attribution": "self"}]}
  ],
  "edges": [
    {"source_label": "DMTH-COF", "target_label": "power conversion efficiency",
     "type": "reports", "condition": "MAPbI3, mesoscopic, 0.50 cm2, champion 20.78% vs pristine 14.7%",
     "direction_note": "", "evidence": [{"source_id": "P1", "paragraph_id": "d0063",
                   "quote": "rise from 14.7% for pristine to 20.78% for the DMTH-COF device"}]}
  ],
  "merge_candidates": [
    {"surfaces": ["Spiro-OMeTAD", "spiro-OMeTAD"], "decision": "merged",
     "basis": "same chemical species, both used as HTL; differ only in capitalisation"},
    {"surfaces": ["MAPbI3", "FA0.9MA0.1PbI2.85Br0.15"], "decision": "kept_separate",
     "basis": "different absorber compositions; not the same physical sample"}
  ],
  "source_conflicts": [
    {"kind": "non_comparable_efficiency",
     "detail": "P1 PCE 20.78% (MAPbI3, 0.50 cm2) vs P2 15-device distribution (FAMA/CsFAMA, 0.14 cm2); P1 itself says cross-study efficiencies are not comparable",
     "items": ["P1/d0070", "P2/Par31"]}
  ],
  "uncertainty": [{"kind": "value_not_reported_in_text", "detail": "...", "items": ["P2/Par31"]}]
}
```

Extraction rules that determine the score:

- **Entity types**: `researcher`, `material`, `method`, `task`, `metric`, `conclusion` (plus
  `dataset`, `model`, `other`). A conclusion is one atomic claim, phrased as a sentence.
- **Relation types**: `uses`, `compares`, `outperforms`, `supports`, `contradicts`, `measures`,
  `evaluated_on`, `reports`, `improves`, `increases`, `decreases`, `part_of`, `produces`,
  `based_on`. Use `increases`/`decreases` when the paper states a directional effect on a
  quantity (activation lowers the first-cycle efficiency); say which quantity in `condition`. Direction is
  source→target; state it in `direction_note` when it could be read either way.
- **Only assert what the sentence asserts.** Co-occurrence is not a relation. A review sentence
  that summarises someone else's result is `attribution: "other"`, not the authors' own result.
- **One relation per supported claim, with its condition.** `outperforms` requires a comparison
  in the text plus the metric; put the metric, sample and condition in `condition`.
- **`quote` must be verbatim from the cited paragraph**, 8–300 characters. Copy it; never paraphrase.

### Step 3 — Align entities (this is where cross-paper graphs usually fail)

Apply these rules and record each decision in `merge_candidates`:

1. Merge true synonyms: abbreviation ↔ full form (`PCE`↔`power conversion efficiency`),
   hyphenation/case variants (`non-radiative`↔`nonradiative`), the same chemical with different
   naming (trivial name ↔ IUPAC), explicit “also called” statements. Give the `basis`.
2. **Do not merge** a generic class with a specific instance (`COFs` vs `DMTH-COF`), or the same
   generic term when the papers study different physical samples (`perovskite` = MAPbI3 in P1 vs
   FA/MA/Cs mixed-cation in P2). Mark `kept_separate` and say why.
   A `kept_separate` decision only holds if the two objects can be apart: nodes are keyed by
   `canonical_key` (default: the label). When two objects share a display label, give each its own
   key — `"label": "perovskite"` with `"canonical_key": "perovskite|MAPbI3"` and
   `"perovskite|CsFAMA"`. If the surfaces collapse to one key, the build reports
   `kept_separate_single_key` rather than logging a decision that was never applied.
3. Do **not** merge two papers' conditions, samples or numeric results into one conclusion.
   “Same method name” never means “same experiment”.
4. Same-name different-entity (e.g. two different “P1” devices, or a person and a material with
   the same acronym): keep separate nodes and note the collision in `uncertainty`.

### Step 4 — Build, query, export

```bash
python3 $SKILL_DIR/scripts/build_graph.py  --bundle /app/work/case_bundle.json \
       --annotations /app/work/annotations.json --out /app/work/graph.json
python3 $SKILL_DIR/scripts/query_graph.py  --graph /app/work/graph.json \
       --out /app/work/queries_result.json
python3 $SKILL_DIR/scripts/export_graph.py --graph /app/work/graph.json \
       --queries /app/work/queries_result.json --outdir /app/output
# Optional: if an editable diagram is delivered, retain both it and its real preview in /app/output.
python3 $SKILL_DIR/scripts/render_svg.py --graph /app/work/graph.json --out /app/output/graph.svg
python3 $SKILL_DIR/scripts/render_png.py --graph /app/work/graph.json --out /app/output/graph.png
python3 $SKILL_DIR/scripts/finalize.py     --bundle /app/work/case_bundle.json \
       --graph /app/work/graph.json --queries /app/work/queries_result.json \
       --out /app/output/result.json --outdir /app/output
```

If the case states specific questions, put them in a `queries.json`
(`{"queries":[{"qid":"Q1","type":"entity","name":"..."}]}`) and pass `--queries`. Otherwise
`query_graph.py` **reads the case task text** and answers the questions it finds there first
(`derived_from: "task"`, each record quoting the original question), then adds the structural
queries; the total is never fewer than four. A question it cannot ground comes back
`undetermined` with the reason, which is a result, not a failure — the challenge asks for the
relations that cannot be determined. Query types: `entity`, `neighbors`, `path`,
`relation_search`, `keyword`, `cross_paper`, `evidence_trace`, `metric_compare`.

`keyword` searches node names, relation conditions and the verified quotes, so a question about a
term that never became a node still returns the passages that discuss it.

`build_graph.py` verifies every quote against the cited paragraph. A quote that cannot be found
is rejected and listed; the node/edge is kept but labelled `evidence_status="unverified"` and
added to `uncertainty`. A near-verbatim quote whose numbers disagree with the paragraph is
rejected too (`numeric mismatch`): one edited digit in a long sentence still scores ~0.95 on
string similarity, so similarity alone never certifies a quote. Fix rejections by re-reading the
paragraph — do not loosen the check.

### Adding a paper later (incremental update)

When a new paper arrives, do **not** rebuild from scratch: rebuild renumbers ids and loses
review. Instead, extract the new paper into its own `annotations.json` (same rules), then merge:

```bash
python3 $SKILL_DIR/scripts/prepare_case.py --case-dir /input --out /app/work/new_bundle.json
python3 $SKILL_DIR/scripts/add_paper.py --graph /app/work/graph.json \
       --bundle /app/work/new_bundle.json --annotations /app/work/new_annotations.json \
       --out /app/work/graph_v2.json --change-log /app/work/change_log.json
```

`add_paper.py` keeps every existing `N####/E####`, merges a new surface into an existing node
only when the canonical key/alias matches **and** the type matches, unions evidence instead of
duplicating an identical `(source, target, type)` edge, and appends `bidirectional_outperforms`
or `relation_conflict` entries it creates. `change_log.json` records added nodes/edges, merged
nodes/edges, conflicts added and rejected quotes. The self-test asserts that adding P2 to a
P1-only graph yields exactly the same node and edge counts as a full build.

### Step 5 — Check, then report

`finalize.py` sets an honest status:

- `success`: every node/edge has a verified quote, ≥3 queries answered/partial, evidence from
  both papers.
- `partial`: graph built but something is missing (listed in `status_reasons`).
- `undetermined`: no usable graph (listed reason).

It maps each declared `output_contract` field to the canonical block
(`entities→nodes`, `relations→edges`, `evidence→evidence_index`, …) and records the mapping in
`output_contract_mapping`. Review `/app/output/result.json`, then answer the user with the
summary, the 3+ query results and the uncertainty items.

---

## Evidence and location rules (non-negotiable)

- Every node and edge cites `source_id`, `paragraph_id`, `quote`; the build step adds the
  surrounding `context` sentence and the `match` level (`exact`/`normalized`/`fuzzy`).
- `annotations.json` may be written in either vocabulary: `nodes`/`edges`/`source_label`/
  `target_label`, or the case's own `entities`/`relations`/`from`/`to`/`relation`, or a bare JSON
  array of records tagged `kind`. Renames are applied and listed in `graph["warnings"]`; the file
  is never silently reinterpreted, and a file whose quotes match no paragraph still stops the run.
- Copy quotes as the text stands. Whitespace and thousands separators are forgiven
  (`1,350 °C` = `1350 °C`); numbers are not — a quote whose digits differ from the paragraph is
  rejected, so never round, rescale or convert a value inside a quote.
- `paragraph_id` is the provider's JATS paragraph id. If the provider gave none, the id is
  derived (`d0001…`) and flagged `paragraph_id_kind="derived"`.
- **Never call a location a PDF page.** There is no PDF page in this contract. Do not write
  “page 1”; cite `P1/Par12` or `P1/d0012`.
- Inline formulas may be linearised in the source. Do not re-derive or “correct” them; quote as given.
- No images, supplementary attachments or underlying clinical/experimental data are available.
  Do not infer numeric values from figures. If a value appears only in a plot, record
  `value_not_reported_in_text` in `uncertainty`.

## Error handling

| Situation | Action |
|---|---|
| `case.json` / `task.md` missing | continue with `corpus-manifest.json`; add a warning to `uncertainty` |
| one paper unreadable / PDF unparseable | build a single-paper graph, `status="partial"`, state which paper failed |
| `corpus-manifest.json` missing | infer sources from material files; `doi/title/authors` stay null; say so |
| paragraph has no id | derived id `d####`, flagged; never presented as original |
| entity name ambiguous | keep candidates separate, list them in the query answer's `candidates` |
| relation evidence conflicts between papers | keep both edges, log `source_disagreement` with both quotes; do not pick one |
| query returns nothing | return `status="undetermined"` with the reason; never invent a path |
| two papers disagree on a number | report both per source; never average, never merge into one claim |

## Self-check before finishing

1. `result.json.validation.checks` are all `true`.
2. Every `output_contract` key is present in `result.json` (see `output_contract_mapping`).
3. `evidence.csv` rows all have non-empty `quote` and a `match` in {exact, normalized, fuzzy}.
4. `result.json.status` is `partial` or better, and every `status_reasons` entry is defensible from
   the material (budget truncation, dropped endpoints, a paper that failed to parse).
5. At least three queries were actually executed and their results carry evidence or an explicit
   `undetermined` reason.
6. `uncertainty` names every unreported value and undetermined relation encountered.
7. If an editable diagram was produced, open its PNG/PDF preview and confirm that it exists and is
   readable. If no diagram was requested, no preview is required.
8. Development tests and the full worked example remain in the source repository, not in the
   runtime submission. Do not treat their example outputs as answers to an official case.

## Minimal example (illustrative, not a graded answer)

Input layout: `/input/case.json` declares `case_id="illustrative-case"` and an `output_contract`;
`/input/environment/resources.yaml` declares `primary-material.json` and `secondary-material.json`.
Each material file contains paragraph records with `source_id`, `paragraph_id` and original `text`.
The following is an interface example only; it is not a formal case or a prepared answer.

```bash
export SKILL_DIR="${SKILL_DIR:-/skills/weekly-skill}"
bash "$SKILL_DIR/run.sh" all --case-dir /input --work /app/work --out /app/output
```

For the quality path, write `/app/work/annotations.json` from the actual paragraphs after the
heuristic draft, then rerun with `--annotations /app/work/annotations.json --no-heuristic`.
The command writes `/app/output/result.json`, `graph.json`, `nodes.csv`, `edges.csv`,
`evidence.csv` and `graph_report.md`. An abridged illustrative result has this shape:

```json
{
  "case_id": "illustrative-case",
  "status": "partial",
  "entities": [{"id": "N0001", "label": "example entity", "type": "other"}],
  "relations": [],
  "queries": [{"qid": "Q1", "status": "undetermined", "reason": "not enough example material"}],
  "uncertainty": [{"kind": "illustrative_example", "detail": "shape demonstration only"}]
}
```

The official run must instead contain the actual extracted nodes/edges, all contract fields,
source-bound evidence, at least three executed queries, honest status, and change/conflict records.

## Limitations

- Extraction quality depends on the reading step; the deterministic fallback
  (`heuristic_extract.py`) is a baseline only and produces many untyped nodes.
- Quote verification is lexical; a paraphrase is rejected even when semantically right — copy quotes.
- Very long paragraphs are not split; a quote longer than the paragraph fails.
- The graph is only as complete as the supplied paragraphs (no figure/supplement mining).
