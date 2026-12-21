# Idempotent event consumer

AI-assisted reserve lab, prepared in advance and published automatically after live generation was unavailable. This is an evergreen engineering example, not breaking release news.

## Design and limitations

A set prevents duplicate effects while Counter aggregates quantities by item. Real consumers need durable transactional deduplication.

**Reference:** https://docs.python.org/3/library/collections.html

## Test

    python -m unittest -v

Synthetic data only; not production-ready.
