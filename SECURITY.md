# Security

These tools touch systems that hold customer data. Treat that accordingly.

- Never commit API keys, passwords, session tokens, or a real `.env` file.
  Configuration is via environment variables; see `.env.example`.
- Never commit customer data, ticket exports, or inventory records from a
  real shop. Sample data in this repo is fictional.
- Read-only by default: tools should not write to a shop's RepairDesk
  account unless the operator explicitly enables it, and any write should
  be verified by reading the result back.
- Report a security issue privately to the maintainer rather than in a
  public issue if it could expose shop or customer data.
