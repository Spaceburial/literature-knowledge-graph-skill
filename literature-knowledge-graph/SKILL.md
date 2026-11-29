---
name: literature-knowledge-graph
description: Build an evidence-bound knowledge graph from the actual papers supplied in /input, answer at least three task queries, and preserve verbatim source evidence and uncertainty. Use for literature entity-relation extraction, cross-paper alignment, incremental updates, and traceable graph queries; not for an ordinary summary that needs no graph or evidence index.
---

# Evidence-bound literature knowledge graph

Work from the supplied case, not from labels, memory, prepared answers, or an organizer baseline. The platform owns the three cases, no-Skill comparison and whiteboard. Do not seek, reconstruct, or submit those controls. This Skill only improves the with-Skill run on the same inputs.

## 1. Case intake and source identity

1. Read `/input/task.md` and `/input/case.json` completely. Preserve the original `case_id` and every original `output_contract` key exactly; do not replace the requested contract with a generic schema.
2. If `environment/resources.yaml` exists, resolve declared material paths relative to its `environment/` directory. Ingest scientific papers, not interface, execution, or tool documents. Read `corpus-manifest.json` and keep each paper's `source_id`, DOI, title, authors, and provider paragraph ids attached to that paper.
3. Read the actual primary and secondary text, prioritizing abstract, results, conclusions, and passages needed by the task. Keep samples, architectures, metrics, conditions, and numbers source-specific. Never fill an unreadable passage from domain knowledge.

## 2. Extraction with auditable evidence

Use node types `researcher`, `material`, `method`, `task`, `metric`, `conclusion`, `dataset`, `model`, and `other`. Each node needs `label`, `type`, optional `aliases` or `canonical_key`, and `mentions`. Each mention needs `source_id`, `paragraph_id`, and a verbatim `quote` from that paragraph.

Use directed edge types such as `uses`, `compares`, `outperforms`, `supports`, `contradicts`, `measures`, `evaluated_on`, `reports`, `improves`, `increases`, `decreases`, `part_of`, `produces`, and `based_on`. Each edge needs `source_label`, `target_label`, `type`, `condition`, and an `evidence` list with the same verified source-location-quote structure. Co-occurrence alone is not a relation.

Keep quotes short, normally 8–300 characters, and copy them exactly. Preserve signs, units, digits, and comparators; whitespace normalization must not alter numerical meaning. Use `attribution="other"` for cited or reviewed claims. Do not infer numerical values from unavailable figures or supplements. Cite provider JATS paragraph ids; if an id had to be derived, flag it as derived rather than presenting a PDF page or block number as a provider id.

## 3. Alignment and conflicts

Merge aliases only when type and textual evidence support identity. Keep generic classes, distinct physical samples, model instances, datasets, conditions, and same-name objects separate. Give different objects with the same display label distinct canonical identities. Record both merges and justified non-merges in `merge_log` with their basis.

Record contradictory or non-comparable claims in `conflict_log`, including the differing conditions and source locations. Never average or silently combine numerical results across papers.

## 4. Real queries

Execute every case-supplied query and otherwise derive at least three meaningful queries from the actual task. Useful operations include entity lookup, neighborhood, evidence tracing, relation search, bounded path finding, cross-paper comparison, and metric comparison. Each query result must include its question, execution status, result subgraph or rows, and supporting evidence. Return `undetermined` with a specific reason when readable materials do not report the requested entity, relation, or value; never manufacture a result.

## 5. Missing, undetermined, and failed are different

- **Material missing/unreadable:** identify the declared source or path and the extraction consequence under `status_reasons` and `uncertainty`.
- **Undetermined:** the material is usable but the requested information is absent or genuinely ambiguous; identify the query and reason.
- **Runtime failure:** identify the failed operation or output and preserve any valid partial graph. Do not relabel a tool failure as missing scientific evidence.

## 6. Outputs and honest status

Create `/app/work` and `/app/output` as needed. Save a valid partial result early, then improve it within the run budget. Write `/app/output/result.json` with the original `case_id`, every requested contract field, `sources`, graph content, evidence, executed queries, `merge_log`, `conflict_log`, `uncertainty`, `status`, and `status_reasons`. When the contract names `entities` and `relations`, populate those fields directly rather than only supplying `nodes` and `edges`. Include an evidence index keyed by source and paragraph when requested.

Use `success` only for a defensible graph with verified evidence, at least three executed answered/partial queries, and evidence from both expected papers. Use `partial` for usable but incomplete output with specific reasons; use `undetermined` when no defensible graph can be produced. Missing evidence, unresolved endpoints, rejected quotes, truncation, and runtime failures must remain visible.

When feasible, also write readable node, edge, evidence, and report exports. The **submitted Skill package** remains text-only and contains no pre-generated official answers; case **runtime artifacts** are generated afresh. If a diagram is explicitly requested, pair an editable `/app/output/graph.svg` with a real `/app/output/graph.png` or PDF preview.

## 7. Incremental update

When adding a paper to an existing graph, preserve existing node and edge ids. Record added, merged, and kept-separate entities, preserved ids, rejected evidence, new edges, and new conflicts in a change log. Do not rebuild away stable identities merely for convenience.

## 8. Illustrative invocation — not an official case or answer

Input: a case with `case_id="illustrative-case"`, two declared papers, and a task requesting a condition-aware comparison. Invocation: apply this Skill to that case's `/input` materials and produce its requested `/app/output/result.json`; do not use any baseline. Output behavior: actual supported entities, relations, evidence, and at least three executed queries; if a requested value is not reported in readable text, that query is `undetermined` with `value_not_reported_in_text`, while unrelated verified graph content remains available.

## Final self-check

Verify JSON syntax, every original contract key, source-to-paper identity, every quote against its cited paragraph, resolved edge endpoints, at least three real query records, separate missing/undetermined/runtime-failure reasons, and complete uncertainty. No bundled helper is required to satisfy these instructions; do not spend the run budget debugging optional tooling.
