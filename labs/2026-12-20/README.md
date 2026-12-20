# Sliding-window API rate limiter

AI-assisted reserve lab, prepared in advance and published automatically after live generation was unavailable. This is an evergreen engineering example, not breaking release news.

## Design and limitations

A per-client deque bounds API traffic using a half-open time window. Input events must be chronological. No distributed synchronization.

**Reference:** https://docs.python.org/3/library/collections.html

## Test

    python -m unittest -v

Synthetic data only; not production-ready.
