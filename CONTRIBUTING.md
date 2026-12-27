# Contributing

This project is built by and for working repair shops.

- **Workflow reports count.** If your shop runs RepairDesk and hits a gap
  these tools don't cover, open an issue describing the workflow. That is
  as valuable as code.
- **No real shop data.** Never include customer names, ticket exports,
  credentials, or screenshots with real data in issues, fixtures, or tests.
  Use fictional sample data like `examples/sample-tickets.json`.
- **Keep it configurable.** Anything shop-specific (statuses, locations,
  thresholds) belongs in configuration, not hardcoded.
- **Tests for logic changes.** Pure-logic modules (triage, matching) should
  stay dependency-free and covered by tests in `tests/`.
