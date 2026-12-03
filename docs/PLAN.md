# groundtruth plan

**Pitch:** Project 1, with the part that makes it an eval project: it measures how well an LLM
judge agrees with human annotators.

**Build (Project 1 requirements, all of them), then add:**
1. **Judge calibration.** Run the AgentScope LLM judge on the same 200 items. Report
   judge-vs-human agreement (Cohen's kappa, per-class confusion) next to human-vs-human.
   Headline question: "Is my judge as consistent with humans as humans are with each other?"
2. **Gold items and annotator quality.** 20 gold items, accuracy per annotator, flag below 70%.
3. **Live progress via SSE.** The researcher page updates as judgements arrive. This closes the streaming gap.
4. **Frontend in React + TypeScript** with a real client store (Redux Toolkit or Zustand). The
   keyboard shortcuts are worth keeping: A / B / T.
5. **Disagreement queue.** Items where annotators split 1-1-1 or the judge disagrees with the
   human majority are surfaced for review. That queue is the most useful output.
6. **Postgres, not SQLite**, with the unique constraint on `(item_id, annotator_id)` doing real work.

**Acceptance tests (write first, from Project 1)**
- 500 concurrent assignment requests never give one item to the same annotator twice.
- Every item ends with exactly 3 judgements.
- Duplicate judgement returns 409.
- Kappa is 1.0 for always-agree, near 0 for random, and does not divide by zero on one class.
- Export is valid JSONL, one line per item, `no_majority` reported on 1-1-1.
- New: judge-vs-human kappa is computed and written into the export.

**Stack:** FastAPI, Postgres, React + TypeScript, SSE, pytest, mypy, Docker Compose.
