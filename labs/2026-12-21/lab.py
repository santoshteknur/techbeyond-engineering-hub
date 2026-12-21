from collections import Counter

def consume(events):
    seen = set()
    quantities = Counter()
    for event_id, item, quantity in events:
        if event_id in seen:
            continue
        seen.add(event_id)
        quantities[item] += quantity
    return dict(quantities)
