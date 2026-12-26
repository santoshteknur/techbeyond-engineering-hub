from collections import OrderedDict

def replay(keys, capacity):
    cache = OrderedDict()
    hits = 0
    for key in keys:
        if key in cache:
            hits += 1
            cache.move_to_end(key)
        elif capacity > 0:
            cache[key] = True
            if len(cache) > capacity:
                cache.popitem(last=False)
    return hits, list(cache)
