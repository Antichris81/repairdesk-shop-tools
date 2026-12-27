# Tool notes

## Open-ticket triage
"Open" means the device status is Pending, In Progress, Waiting for Parts,
or Waiting on Customer. The queue is shown newest first; tickets older than
a configurable threshold are flagged as aging so they surface before the
customer calls. Will-call tickets (device still with the customer) are
flagged so staff know a part arriving means a phone call, not bench work.

## Delivery-to-ticket matching
Supplier deliveries often arrive as one box of unnumbered parts with no
packing slip. Each part is matched against Waiting-for-Parts tickets by
device model and repair type; the output is the ticket number and customer
to call. Uncertain matches are labeled uncertain, never silently assigned.

## Parts inventory lookup
Barcode-first: scan a part to check it in with quantity and shelf location,
scan or search to answer "do we have one?" before ordering, and decrement
when a part is pulled for a ticket. A waiting-ticket check runs on check-in
so a part that a ticket is waiting on is flagged immediately.

## Bench-note formatter
One shorthand line including the ticket number goes in; a polished,
past-tense diagnostic note comes out. The formatter must never invent work
that was not in the shorthand, and a note only counts as added after it is
read back from the ticket.
