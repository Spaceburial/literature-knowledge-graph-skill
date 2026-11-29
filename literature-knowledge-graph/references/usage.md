# Usage and interface reference

This reference documents the reusable interface for `literature-knowledge-graph`. It contains no official test
case, whiteboard, prepared answer, or pre-generated formal result. The evaluator's scored execution path is the
short `SKILL.md`; reading this reference is not required during an official case.

## Purpose and trigger boundary

Use the Skill when a user needs a queryable entity-relation graph from one or more research papers, with
source-bound evidence, alias alignment, conflict records, or incremental updates. Do not trigger it for an
ordinary summary, translation, or single-paper answer that needs no graph or evidence index.

The method is domain-independent. Entity labels, relations, conditions, and numbers must come from the actual
supplied papers rather than from a field label or prior knowledge.

## Dependencies and installation

The instruction-only path requires an Agent capable of reading the supplied files and writing JSON. No helper
script, network service, package installation, or external API is required.

The optional local automation uses Python 3.9+, Bash, and the Python standard library. PDF extraction, when a
case actually provides PDF rather than text, uses preinstalled `pdftotext`, with already-installed `pypdf` as
fallback. Optional PNG rendering uses preinstalled Matplotlib. Copy the complete Skill directory to the chosen
Skill location; keep `SKILL.md`, `scripts/`, `schema/`, and `templates/` together. Do not move individual scripts
away from their relative paths.

## Inputs

The official runtime provides `/input/task.md` and `/input/case.json`. The case identifier and every original
`output_contract` field are mandatory. Scientific materials are declared by `environment/resources.yaml` when
present; bundled paths are relative to that manifest's `environment/` directory. `corpus-manifest.json` binds
each source to its own DOI, title, authors, hashes, and license. Primary and secondary papers are independent
sources, not alternative formats of one paper.

For local use, supply an equivalent case directory. Do not substitute the worked development example for an
official case or treat any baseline as an answer.

## Invocation

### Agent instruction mode — official scored path

Provide the case and ask: “Build an evidence-bound knowledge graph from these papers, execute the requested
queries, and preserve source paragraph evidence and uncertainty.” The Agent applies `SKILL.md`, reads the real
materials, and writes `/app/output/result.json`. No helper invocation is mandatory.

### Optional local automation

On a self-hosted system with the dependencies above, an equivalent invocation is:

```bash
bash /path/to/literature-knowledge-graph/run.sh all \
  --case-dir /path/to/input --work /path/to/work --out /path/to/output
```

To use reviewed annotations rather than a heuristic draft, add
`--annotations /path/to/annotations.json --no-heuristic`. To use a case-supplied query set, add
`--queries /path/to/queries.json`. A failed stage returns nonzero; inspect the partial output and stated error
rather than fabricating completion.

## Outputs

The main output is `result.json`. Preserve `case_id` and every original `output_contract` key. The development
case uses `entities`, `relations`, `queries`, `evidence`, `merge_log`, `conflict_log`, `uncertainty`, `status`,
and `case_id`; an actual case's contract takes precedence. Also retain `sources`, `status_reasons`, and change
records so that source identity and incremental updates remain auditable.

Each substantive node and directed edge carries `source_id`, provider `paragraph_id`, and a verbatim `quote`.
Queries return their execution status, result subgraph or rows, and supporting evidence. Readable node, edge,
evidence, and report exports may accompany the JSON. Runtime-generated editable diagrams require a real PNG or
PDF preview; such binary case artifacts are separate from the text-only Skill submission.

Status meanings:

- `success`: a defensible graph with verified evidence, at least three executed answered/partial queries, and
  evidence from both expected papers.
- `partial`: usable output with explicitly identified missing text, rejected evidence, truncation, unresolved
  endpoints, or runtime limitations.
- `undetermined`: no defensible graph can be produced, or a particular query is not answered by the readable
  material. Query-level undetermined results do not erase unrelated verified graph content.

Material missing/unreadable, genuinely undetermined information, and runtime failure are different categories
and must be reported separately.

## Minimal illustrative example

This example is synthetic and only demonstrates the interface.

Input: `case_id="illustrative-case"`, two declared paper texts, and a task asking for a condition-aware
cross-paper comparison.

Invocation: apply the Agent instruction mode above to that case directory. Do not supply a whiteboard or answer.

Abridged output shape:

```json
{
  "case_id": "illustrative-case",
  "status": "partial",
  "entities": [],
  "relations": [],
  "queries": [
    {
      "qid": "Q1",
      "question": "Is the requested numerical comparison reported?",
      "status": "undetermined",
      "reason": "value_not_reported_in_text",
      "evidence": []
    }
  ],
  "evidence": {},
  "merge_log": [],
  "conflict_log": [],
  "uncertainty": [
    {"kind": "illustrative_example", "detail": "not an official case result"}
  ]
}
```

A real run must replace the illustrative placeholders with actual verified graph content, satisfy every
case-specific contract field, and execute at least three meaningful queries. Empty arrays here are not a target
output or a passing scientific result.

## Method and limits

The Skill prioritizes source identity, explicit relation direction and conditions, conservative alias merging,
and evidence-bound queries. It preserves conflicting or non-comparable claims instead of averaging them. It
does not infer unavailable figure pixels, supplements, underlying clinical or experimental measurements, or
PDF page numbers that were not provided. Derived paragraph ids remain flagged as derived.

When a new paper is added, preserve existing node and edge ids and record additions, merges, kept-separate
objects, rejected evidence, and new conflicts. Generic method or material terms do not prove that two papers
used the same physical sample, model instance, dataset, or experimental condition.

## Maintenance and validation

Public source: https://github.com/Spaceburial/literature-knowledge-graph-skill/tree/main/literature-knowledge-graph

The source repository contains development tests and a separately marked worked example; they are excluded from
the official runtime submission. The 77-point runtime instruction set is preserved in `SKILL.md`. This reference
only adds reusable interface documentation and does not replace the case-specific scientific reading.
