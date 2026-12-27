"""Open-ticket triage core.

Filters a list of RepairDesk-shaped ticket dicts down to the work queue a
shop actually owns, newest first, and flags tickets that have been sitting
long enough to need attention before the customer calls.

Ticket dicts are expected to carry (at least):
    id / order_id   ticket identifier, e.g. "T-1234"
    status          device/ticket status string
    created_at      ISO-8601 timestamp
    customer_name   optional
    device_location optional, e.g. "Will Call"

No network calls and no credentials live here; fetching tickets from the
RepairDesk API is a separate, configurable layer.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

OPEN_STATUSES = {
    "pending",
    "in progress",
    "waiting for parts",
    "waiting on customer",
}

WILL_CALL_LOCATIONS = {"will call", "will-call", "with customer"}


def _parse_time(value: str) -> datetime:
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def open_tickets(tickets: list[dict]) -> list[dict]:
    """Tickets still in the shop's queue, newest first."""
    queue = [
        t for t in tickets
        if str(t.get("status", "")).strip().lower() in OPEN_STATUSES
    ]
    return sorted(queue, key=lambda t: _parse_time(t["created_at"]), reverse=True)


def annotate(tickets: list[dict], *, now: datetime, aging_days: int = 7) -> list[dict]:
    """Add age_days, aging, and will_call flags to each ticket (copies)."""
    out = []
    for ticket in tickets:
        item = dict(ticket)
        age = (now - _parse_time(ticket["created_at"])).days
        item["age_days"] = age
        item["aging"] = age >= aging_days
        location = str(ticket.get("device_location") or "").strip().lower()
        item["will_call"] = location in WILL_CALL_LOCATIONS
        out.append(item)
    return out


def triage(tickets: list[dict], *, now: datetime | None = None,
           aging_days: int = 7) -> list[dict]:
    return annotate(open_tickets(tickets),
                    now=now or datetime.now(timezone.utc),
                    aging_days=aging_days)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python -m repairdesk_shop_tools.triage <tickets.json>",
              file=sys.stderr)
        return 2
    tickets = json.loads(Path(argv[1]).read_text())
    for item in triage(tickets):
        flags = []
        if item["aging"]:
            flags.append(f"AGING {item['age_days']}d")
        if item["will_call"]:
            flags.append("WILL CALL")
        suffix = f"  [{' · '.join(flags)}]" if flags else ""
        print(f"{item.get('order_id', item.get('id', '?'))}  "
              f"{item.get('status', '')}  "
              f"{item.get('customer_name', '')}{suffix}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
