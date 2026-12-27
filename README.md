# RepairDesk Shop Tools

Open-source workflow tools for independent repair shops that run on
[RepairDesk](https://www.repairdesk.co/).

RepairDesk handles ticketing well. What shops still do by hand every day is
everything around the ticket: figuring out whether a part is already on the
shelf, matching a box of unnumbered parts to the tickets waiting on them,
noticing which older repairs have quietly fallen out of the queue, and
writing bench notes consistent enough that the next tech (or the customer)
can tell what was actually done.

This project collects tools built to close those gaps in a working shop and
generalizes them so any RepairDesk shop can use them.

## Status

Early, and honest about it. The workflows below run daily in one real shop
with 3,000+ historical RepairDesk tickets. This repository is where the
shop-specific versions get sanitized, generalized, documented, and tested
for other shops. No customer data, credentials, or shop-specific details
belong in this repo — ever (see [SECURITY.md](SECURITY.md)).

## The tools

- **Open-ticket triage** — a queue view filtered to the statuses that mean
  "still our problem" (Pending, In Progress, Waiting for Parts, Waiting on
  Customer), newest first, with aging flags so older repairs surface before
  the customer calls asking. A first generic core lives in
  `src/repairdesk_shop_tools/triage.py`.
- **Delivery-to-ticket matching** — match each incoming part against
  "Waiting for Parts" tickets and return the ticket number and customer to
  call, flagging will-call tickets (device still with the customer) so the
  shop knows to ask them to bring it in.
- **Parts inventory lookup** — barcode-first check-in/check-out of parts
  against tickets, with shelf/location tracking, so "do we have one?" is a
  scan instead of a dig through cabinets.
- **Bench-note formatter** — one shorthand line from a technician (ticket
  number included) turned into a polished, consistent diagnostic note,
  without inventing work that wasn't in the shorthand.

## Why

Independent repair shops everywhere run the same daily workflows on
RepairDesk, and there is almost no open-source tooling around its API.
Every shop either reinvents these workflows in spreadsheets or does them
from memory. This project is maintained by a working repair technician who
uses these tools on the bench every day.

## Getting started

The triage core has no dependencies beyond Python 3.10+:

```bash
PYTHONPATH=src python3 -m repairdesk_shop_tools.triage examples/sample-tickets.json
```

Configuration for API-backed tools is via environment variables; copy
`.env.example` to `.env` and fill in your own shop's values. Never commit
a real `.env`.

## Roadmap

See [ROADMAP.md](ROADMAP.md). Short version: generalize each tool, add
tests against documented RepairDesk API behavior, and ship a first release
another shop can install from the README alone.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). If you run a RepairDesk shop and
hit one of these gaps, an issue describing your workflow is as valuable as
code.

## License

License to be finalized before the first public release (MIT is the
intended default).
