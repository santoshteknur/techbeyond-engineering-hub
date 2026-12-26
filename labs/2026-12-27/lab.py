from collections import deque

def dispatch(tenants):
    active = deque((name, deque(items)) for name, items in tenants.items() if items)
    result = []
    while active:
        name, jobs = active.popleft()
        result.append((name, jobs.popleft()))
        if jobs:
            active.append((name, jobs))
    return result
