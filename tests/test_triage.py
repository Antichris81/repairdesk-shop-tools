from datetime import datetime, timezone

from repairdesk_shop_tools.triage import triage

NOW = datetime(2026, 12, 27, tzinfo=timezone.utc)

TICKETS = [
    {"order_id": "T-1", "status": "Waiting for Parts",
     "created_at": "2026-12-20T14:30:00Z", "device_location": "Will Call"},
    {"order_id": "T-2", "status": "In Progress",
     "created_at": "2026-12-26T16:05:00Z", "device_location": "Phone Mat"},
    {"order_id": "T-3", "status": "Completed",
     "created_at": "2026-12-26T17:40:00Z"},
    {"order_id": "T-4", "status": "Pending",
     "created_at": "2026-12-05T09:12:00Z"},
]


def test_only_open_statuses_newest_first():
    result = triage(TICKETS, now=NOW)
    assert [t["order_id"] for t in result] == ["T-2", "T-1", "T-4"]


def test_aging_and_will_call_flags():
    result = {t["order_id"]: t for t in triage(TICKETS, now=NOW)}
    assert result["T-4"]["aging"] is True
    assert result["T-2"]["aging"] is False
    assert result["T-1"]["will_call"] is True
    assert result["T-2"]["will_call"] is False
