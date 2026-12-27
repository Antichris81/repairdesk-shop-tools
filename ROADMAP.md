# Roadmap

## Now — foundation
- [x] Repository structure, README, contribution and security docs
- [x] Generic open-ticket triage core with sample data and tests
- [ ] Finalize license (MIT intended) and publish the repository

## Next — generalize the in-shop tools
- [ ] RepairDesk API client layer (config via environment, no hardcoded shop)
  - Handle known API behavior: fixed 25-per-page ticket lists, pagination,
    read-only ticket device fields, internal id vs. T-number distinction
- [ ] Delivery-to-ticket matching as a standalone module
- [ ] Parts inventory lookup (barcode in/out, shelf locations)
- [ ] Bench-note formatter (one shorthand line in, consistent note out)

## Later — make it usable by other shops
- [ ] Install-from-README quickstart, verified by a shop that isn't ours
- [ ] Tests against documented API behavior with recorded fixtures
- [ ] Aging-repair alerts and order-to-ticket linking
- [ ] First tagged release
