# groundtruth

Human feedback platform that produces ground-truth labels, measures how much annotators
agree, and calibrates an LLM judge against them.

Headline question: *is my LLM judge as consistent with humans as humans are with each other?*

## Status

Early scaffolding. Built bottom-up, one layer at a time (see [docs/PLAN.md](docs/PLAN.md)).

## Planned stack

FastAPI, Postgres, React + TypeScript, SSE, pytest, mypy, Docker Compose.
