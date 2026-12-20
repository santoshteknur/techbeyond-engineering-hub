from collections import defaultdict, deque

def simulate(events, limit, window):
    accepted = []
    buckets = defaultdict(deque)
    for client, timestamp in events:
        q = buckets[client]
        while q and q[0] <= timestamp - window:
            q.popleft()
        allowed = len(q) < limit
        if allowed:
            q.append(timestamp)
        accepted.append(allowed)
    return accepted
