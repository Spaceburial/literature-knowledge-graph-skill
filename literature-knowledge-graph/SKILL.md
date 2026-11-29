---
name: literature-knowledge-graph
description: Build and query an evidence-bound knowledge graph from research papers. Extract typed entities and directed relations, verify source_id/paragraph_id/quote evidence, align aliases without merging distinct samples, execute at least three task queries, and write /app/output/result.json with all contract fields. Use for literature extraction, cross-paper comparison, evidence tracing, and incremental graph updates.
---

# Literature knowledge graph

## Runtime contract

The evaluator installs this Skill at `/skills/weekly-skill`. Inputs are under `/input`; use `/app/work` for intermediate files and `/app/output` for actual case results. Work from the supplied papers, never from labels, memory, or prepared answers.

Set the Skill directory once:

```bash
export SKILL_DIR="${SKILL_DIR:-/skills/weekly-skill}"   # adjust if installed elsewhere
```

Use `bash "$SKILL_DIR/run.sh" ...`, not `./run.sh`. Every script also runs with `python3`.

The default pipeline needs Python 3.9+, Bash and the Python standard library. PDF text extraction uses preinstalled `pdftotext`, with already-installed `pypdf` as fallback. PNG generation uses preinstalled Matplotlib only when requested. No network or silent installation is required.

The **submitted Skill package** is text-only. That restriction does not apply to case **runtime artifacts**: `/app/output` may retain PNG/PDF. An editable diagram must have a real PNG/PDF preview.

## Procedure

### 1. Read and normalize the actual case

Read `/input/task.md` and `/input/case.json`; record `case_id` and every original `output_contract` field. If `environment/resources.yaml` exists, resolve bundled paths relative to its `environment/` directory and distinguish papers from interface, execution and tool documents. Read `corpus-manifest.json` and never copy one paper's DOI/title/authors onto another.

Read enough of each paper, including abstract, results and conclusions, before extracting. Then run:

```bash
python3 "$SKILL_DIR/scripts/prepare_case.py" --case-dir /input --out /app/work/case_bundle.json
```

The normalizer preserves source and JATS paragraph ids, records selected declared materials, and derives flagged `d####` ids only when no provider id exists. Read all warnings. If the corpus threatens the 64-request/900-second budget, add `--max-paragraphs 120 --max-chars 400000`; truncation is reported and forces an honest partial status.

### 2. Draft, read, then improve annotations

Create a well-formed draft immediately:

```bash
python3 "$SKILL_DIR/scripts/heuristic_extract.py" --bundle /app/work/case_bundle.json \
  --out /app/work/annotations.json
```

Read `case_bundle.json` by source and section, then revise `/app/work/annotations.json`. The deterministic draft is a fallback, not the quality target. Keep it valid after every edit. Its main keys are `nodes`, `edges`, `merge_candidates`, `source_conflicts`, and `uncertainty`; see `schema/graph.schema.json` and `templates/annotations.template.json`.

Node types: `researcher`, `material`, `method`, `task`, `metric`, `conclusion`, plus `dataset`, `model`, `other`. Relation types: `uses`, `compares`, `outperforms`, `supports`, `contradicts`, `measures`, `evaluated_on`, `reports`, `improves`, `increases`, `decreases`, `part_of`, `produces`, `based_on`.

Each node has `label`, `type`, optional `aliases`/`canonical_key`, and `mentions`. Each edge has `source_label`, `target_label`, `type`, `condition`, optional `direction_note`, and `evidence`. Every substantive mention and edge evidence record contains:

```json
{"source_id":"P1","paragraph_id":"Par12","quote":"an exact short substring from that paragraph","attribution":"self"}
```

Use `attribution="other"` for cited or reviewed work. Co-occurrence is not a relation. Preserve sample, metric and experimental condition in `condition`; do not merge numerical results across papers.

### 3. Align entities conservatively

Merge abbreviations, formatting variants and supported synonyms only when type and identity agree, and record the basis in `merge_candidates`. Keep generic classes, distinct physical samples, model instances, datasets and same-name objects separate. Record justified `kept_separate` decisions.

Nodes sharing a display label but representing different objects need distinct `canonical_key` values. Otherwise a non-merge decision cannot be applied and will be reported as `kept_separate_single_key`.

### 4. Build, query and export

```bash
python3 "$SKILL_DIR/scripts/build_graph.py" --bundle /app/work/case_bundle.json \
  --annotations /app/work/annotations.json --out /app/work/graph.json
python3 "$SKILL_DIR/scripts/query_graph.py" --graph /app/work/graph.json \
  --out /app/work/queries_result.json
python3 "$SKILL_DIR/scripts/export_graph.py" --graph /app/work/graph.json \
  --queries /app/work/queries_result.json --outdir /app/output
python3 "$SKILL_DIR/scripts/finalize.py" --bundle /app/work/case_bundle.json \
  --graph /app/work/graph.json --queries /app/work/queries_result.json \
  --out /app/output/result.json --outdir /app/output
```

`build_graph.py` verifies every quote against the cited paragraph and rejects numeric mismatches. Do not loosen verification to make a quote pass. The query stage reads task questions first, then adds structural queries; execute at least three. Supported types include `entity`, `neighbors`, `path`, `relation_search`, `keyword`, `cross_paper`, `evidence_trace`, and `metric_compare`. An unsupported answer is `undetermined` with a reason, never invented.

For a case-supplied query file, pass `--queries /path/to/queries.json` to `query_graph.py`. For one-command execution, use:

```bash
bash "$SKILL_DIR/run.sh" all --case-dir /input --work /app/work --out /app/output \
  --annotations /app/work/annotations.json --no-heuristic
```

If `/app/work/annotations.json` does not yet exist, omit `--no-heuristic` to create the draft first. A failed stage aborts instead of writing a fabricated complete result.

### 5. Optional diagrams and incremental update

Only when a diagram is requested:

```bash
python3 "$SKILL_DIR/scripts/render_svg.py" --graph /app/work/graph.json --out /app/output/graph.svg
python3 "$SKILL_DIR/scripts/render_png.py" --graph /app/work/graph.json --out /app/output/graph.png
```

An explicitly requested missing renderer or graph is an error. `run.sh all --diagrams` writes editable Mermaid/GraphML/SVG plus the required PNG preview.

When adding a paper later, preserve existing ids rather than rebuilding from scratch:

```bash
python3 "$SKILL_DIR/scripts/add_paper.py" --graph /app/work/graph.json \
  --bundle /app/work/new_bundle.json --annotations /app/work/new_annotations.json \
  --out /app/work/graph_v2.json --change-log /app/work/change_log.json
```

Record added/merged nodes and edges, preserved ids, rejected evidence and new conflicts.

## Evidence and reporting rules

- `quote` is verbatim, normally 8–300 characters. Whitespace and thousands-separator normalization may be accepted; changed digits are not.
- Cite provider `source_id` and JATS `paragraph_id`. Derived ids remain flagged. Never present a derived PDF page or block number as an original page/paragraph id.
- Do not infer values from unavailable figures, supplements or underlying experimental data. Record `value_not_reported_in_text` where applicable.
- Keep source disagreements and conflicting evidence; never average them into one claim.
- `result.json` must contain the original `case_id`, every original `output_contract` field, honest `status`, `status_reasons`, `sources`, graph content, evidence, executed queries, change/conflict records, and `uncertainty`.
- `success` requires complete verified evidence, at least three answered/partial queries and evidence from both expected papers. Missing text, unreadable papers, unverified evidence or dropped endpoints produce `partial` with specific reasons; no usable graph is `undetermined`.

## Failure handling

Missing case metadata, unreadable paper, absent manifest, ambiguous entity, conflicting sources and empty query results must all leave explicit warnings or uncertainty entries. Continue with a partial graph when defensible; otherwise fail clearly. Never fill gaps from domain labels or prior knowledge.

## Minimal example — illustrative only, not a graded answer

For `/input/case.json` with `case_id="illustrative-case"` and declared papers under `/input/environment/`, run:

```bash
bash "$SKILL_DIR/run.sh" all --case-dir /input --work /app/work --out /app/output
```

An abridged interface-only result shape is:

```json
{"case_id":"illustrative-case","status":"partial","entities":[],"relations":[],"queries":[{"qid":"Q1","status":"undetermined","reason":"illustrative interface example"}],"uncertainty":[{"kind":"illustrative_example","detail":"not an official case result"}]}
```

An official run must instead contain actual extracted content, all contract fields, verified evidence and at least three executed queries.

## Final self-check

Check that all contract keys exist, validation checks pass, every evidence row has a verified quote and source location, at least three queries were executed, all status reasons and uncertainty items are supported by the material, and any editable diagram has a readable PNG/PDF preview. Development tests and worked outputs remain in the source repository, not in the runtime submission.
