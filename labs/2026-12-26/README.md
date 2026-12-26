# LRU inference result cache

AI-assisted reserve lab, prepared in advance and published automatically after live generation was unavailable. This is an evergreen engineering example, not breaking release news.

## Design and limitations

OrderedDict tracks recent access so cached responses evict the least recently used key. No concurrency or TTL is modeled.

**Reference:** https://docs.python.org/3/library/collections.html

## Test

    python -m unittest -v

Synthetic data only; not production-ready.
