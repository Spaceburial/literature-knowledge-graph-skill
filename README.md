# literature-knowledge-graph

A Bohrium **Skill** that turns a small corpus of research papers into an evidence-bound, queryable
knowledge graph. Every entity and every relation carries `source_id` + `paragraph_id` + a verbatim
quote; aliases are aligned across papers with explicit merge / non-merge decisions; at least three
real queries are answered with evidence and an explicit `undetermined` branch.

Built for the Bohrium *AI 产品挑战赛* — 文献知识图谱构建. Submitted as a Skill: the platform installs
it, runs its own DeepSeek Harness on three held-out cases, and grades that run, not our demo output.

- Skill entry point: [`literature-knowledge-graph/SKILL.md`](literature-knowledge-graph/SKILL.md)
- Worked example (two real open-access papers, 35 nodes / 34 edges / 6 queries):
  [`literature-knowledge-graph/examples/demo_perovskite/`](literature-knowledge-graph/examples/demo_perovskite/)
- Method and limits: [`docs/METHOD.md`](literature-knowledge-graph/docs/METHOD.md),
  [`docs/LIMITATIONS.md`](literature-knowledge-graph/docs/LIMITATIONS.md)
- Every attempt and what it taught: [`docs/ATTEMPTS.md`](literature-knowledge-graph/docs/ATTEMPTS.md)

## Quickstart

```bash
cd literature-knowledge-graph
bash run.sh all --case-dir examples/demo_perovskite/input \
     --annotations examples/demo_perovskite/annotations.example.json \
     --queries examples/demo_perovskite/queries.example.json \
     --work work --out out
cat out/result.json | head -40
```

Requirements: Python 3.9+, standard library only. `matplotlib` is optional and only used for the
`--png` preview.

## What it guarantees

- **No invented evidence.** `scripts/verify_evidence.py` is the only component allowed to call a
  quote verified; exact / whitespace-normalised / fuzzy / not-found are distinguished, numbers are
  compared strictly, and an unverifiable quote is rejected rather than softened.
- **No silent merges.** Two surfaces merge only when their types agree; every merge and every
  refused merge goes into `merge_log` with its basis.
- **No silent empties.** An empty corpus, annotations that match no paragraph, or a missing query
  file exit non-zero with a reason instead of producing a plausible-looking empty result.
- **Uncertainty stays visible.** Unverified nodes and edges are kept but marked, cross-paper
  conflicts are logged with both quotes, and `result.json` reports `status` honestly (`partial`
  when the case is incomplete).
- **Answer directories stay plain.** The submission pre-check refuses `.mmd`, `.graphml`, `.png`,
  `.jsonl`, `.tsv`, `.log`, `.ps1` in an answer directory, and requires a top-level `SKILL.md`;
  diagram and preview forms are opt-in (`--diagrams`, `--png`) and never written by default.

## Tests

```bash
cd literature-knowledge-graph
bash run.sh verify        # 34 self-test + 102 regression checks (R1–R18)
bash run.sh test          # self-test only
python3 tests/regression/regression.py   # regression only
```

CI runs both suites on every push (`.github/workflows/tests.yml`).

## Licence

MIT — see [LICENSE](LICENSE).
