"""Seven distinct offline engineering labs for recovery, not current-release news."""
from daily import ROOT, DAY, history, check_code
import hashlib
import json

REFERENCE = "https://docs.python.org/3/library/collections.html"
# Each case is (arguments, expected output). All use synthetic data.
LABS = [
    ("Sliding-window API rate limiter", "A per-client deque bounds API traffic using a half-open time window. Input events must be chronological. No distributed synchronization.", '''from collections import defaultdict, deque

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
''', [(([('a',0),('a',1),('a',2)],2,10),[True,True,False]), (([('a',0),('a',10)],1,10),[True,True]), (([('a',0),('b',0)],1,10),[True,True]), (([],1,10),[])]),
    ("Idempotent event consumer", "A set prevents duplicate effects while Counter aggregates quantities by item. Real consumers need durable transactional deduplication.", '''from collections import Counter

def consume(events):
    seen = set()
    quantities = Counter()
    for event_id, item, quantity in events:
        if event_id in seen:
            continue
        seen.add(event_id)
        quantities[item] += quantity
    return dict(quantities)
''', [(([('a','tea',2),('a','tea',2)],),{'tea':2}), (([('a','tea',2),('b','tea',3)],),{'tea':5}), (([],),{}), (([('a','tea',1),('b','coffee',4)],),{'tea':1,'coffee':4})]),
    ("LRU inference result cache", "OrderedDict tracks recent access so cached responses evict the least recently used key. No concurrency or TTL is modeled.", '''from collections import OrderedDict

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
''', [((['a','b','a','c'],2),(1,['a','c'])), ((['a','b','a'],1),(0,['a'])), ((['a','a'],0),(0,[])), (([],2),(0,[]))]),
    ("Fair multi-tenant work scheduler", "A deque rotates tenant queues, allocating one work item per active tenant. Equal item cost is assumed; no priority or persistence.", '''from collections import deque

def dispatch(tenants):
    active = deque((name, deque(items)) for name, items in tenants.items() if items)
    result = []
    while active:
        name, jobs = active.popleft()
        result.append((name, jobs.popleft()))
        if jobs:
            active.append((name, jobs))
    return result
''', [(({'a':[1,2],'b':[3]},),[('a',1),('b',3),('a',2)]), (({'a':[],'b':[1]},),[('b',1)]), (({},),[]), (({'a':[1,2]},),[('a',1),('a',2)])]),
    ("Bounded dead-letter queue simulation", "A deque executes bounded retry attempts, then collects permanently failing messages. The input encodes the number of failures before success. No broker or backoff timer.", '''from collections import deque

def process(messages, max_attempts):
    pending = deque((name, failures, 1) for name, failures in messages)
    delivered, dead = [], []
    while pending:
        name, failures, attempt = pending.popleft()
        if attempt > max_attempts:
            dead.append(name)
        elif failures < attempt:
            delivered.append(name)
        else:
            pending.append((name, failures, attempt + 1))
    return delivered, dead
''', [(([('a',2)],3),(['a'],[])), (([('a',3)],3),([],['a'])), (([('a',0),('b',1)],2),(['a','b'],[])), (([('a',0)],0),([],['a']))]),
    ("Streaming anomaly frequency detector", "Counter tracks label frequencies in a bounded window and flags labels at or above a threshold. It detects repetition, not statistical novelty.", '''from collections import Counter, deque

def detect(labels, window, threshold):
    recent = deque()
    counts = Counter()
    result = []
    for label in labels:
        recent.append(label)
        counts[label] += 1
        if len(recent) > window:
            counts[recent.popleft()] -= 1
        result.append(counts[label] >= threshold)
    return result
''', [((['x','x','y'],3,2),[False,True,False]), ((['x','y','x'],2,2),[False,False,False]), ((['x'],1,1),[True]), (([],3,2),[])]),
    ("Dependency-aware agent task scheduling", "Indegree counts and a deque perform topological ordering with cycle detection. Task names must be unique; prerequisites must exist. No parallel execution.", '''from collections import defaultdict, deque

def order(tasks):
    remaining = {name: len(deps) for name, deps in tasks.items()}
    successors = defaultdict(list)
    for name, deps in tasks.items():
        for dep in deps:
            if dep not in tasks:
                return None
            successors[dep].append(name)
    ready = deque(name for name in tasks if not remaining[name])
    result = []
    while ready:
        name = ready.popleft()
        result.append(name)
        for child in successors[name]:
            remaining[child] -= 1
            if not remaining[child]:
                ready.append(child)
    return result if len(result) == len(tasks) else None
''', [(({'a':[],'b':['a']},),['a','b']), (({'a':['b'],'b':['a']},),None), (({'a':['missing']},),None), (({},),[])])
]
FUNCTIONS = ["simulate", "consume", "replay", "dispatch", "process", "detect", "order"]

def main():
    if (ROOT / "labs" / DAY).exists():
        return
    used = {m.get("title") for m in history()}
    for (title, design, code, cases), fn in zip(LABS, FUNCTIONS):
        if title in used:
            continue
        tests = "import unittest\nfrom lab import " + fn + "\n\nclass TestLab(unittest.TestCase):\n"
        for i, (args, expected) in enumerate(cases):
            arguments = ", ".join(repr(arg) for arg in args)
            tests += f"    def test_case_{i}(self):\n        self.assertEqual({fn}({arguments}), {expected!r})\n"
        check_code(code)
        check_code(tests, True)
        draft = ROOT / "draft"
        draft.mkdir(exist_ok=False)
        code = code.strip()
        (draft / "lab.py").write_text(code + "\n")
        (draft / "test_lab.py").write_text(tests)
        meta = {"day": DAY, "title": title, "repo": "reserve", "source": REFERENCE, "published": "reference", "engine": "AI-assisted curated reserve", "sha256": hashlib.sha256(code.encode()).hexdigest()}
        (draft / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")
        (draft / "README.md").write_text(f"# {title}\n\nAI-assisted reserve lab, prepared in advance and published automatically after live generation was unavailable. This is an evergreen engineering example, not breaking release news.\n\n## Design and limitations\n\n{design}\n\n**Reference:** {REFERENCE}\n\n## Test\n\n    python -m unittest -v\n\nSynthetic data only; not production-ready.\n")
        return
    raise RuntimeError("Reserve exhausted. No duplicate or filler published.")

if __name__ == "__main__":
    main()
