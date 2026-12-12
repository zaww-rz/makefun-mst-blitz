"""Kit examples + edge cases + fuzz vs Prim + timing."""
import heapq, os, random, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(inp: bytes) -> str:
    with tempfile.TemporaryDirectory() as td:
        i, o = os.path.join(td, "in"), os.path.join(td, "out")
        os.makedirs(i); os.makedirs(o)
        open(os.path.join(i, "t.in"), "wb").write(inp)
        env = dict(os.environ, MAKEFUN_INPUT_DIR=i, MAKEFUN_OUTPUT_DIR=o)
        subprocess.run([sys.executable, os.path.join(ROOT, "main.py")],
                       env=env, check=True, timeout=60)
        return open(os.path.join(o, "t.out")).read()


def ref(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((w, v)); adj[v].append((w, u))
    seen, heap, total, cnt = bytearray(n), [(0, 0)], 0, 0
    while heap:
        w, u = heapq.heappop(heap)
        if seen[u]:
            continue
        seen[u] = 1; total += w; cnt += 1
        for w2, v in adj[u]:
            if not seen[v]:
                heapq.heappush(heap, (w2, v))
    return total if cnt == n else -1


# Kit examples verbatim (incl. >2^63 answer, loops, parallel edges).
assert run(b"4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n") == "6\n"
assert run(b"3 1\n0 1 7\n") == "-1\n"
assert run(b"5 6\n0 1 2\n1 2 2\n2 3 2\n3 4 2\n0 4 9\n1 3 1\n") == "7\n"
assert run(b"1 0\n") == "0\n"
assert run(b"2 0\n") == "-1\n"
assert run(b"6 11\n0 0 5\n0 1 4611686018427387903\n1 0 4611686018427387902\n"
           b"2 2 0\n1 2 4611686018427387903\n2 3 0\n3 4 9007199254740993\n"
           b"4 3 9007199254740995\n4 5 4611686018427387903\n"
           b"3 5 4611686018427387903\n5 5 1\n") == "13844065254536904701\n"
assert run(b"1 3\n0 0 0\n0 0 5\n0 0 9\n") == "0\n"  # one vertex + loops

# Fuzz vs Prim: loops, parallel edges, zero/huge weights, disconnected.
random.seed(20261212)
for trial in range(200):
    n = random.randint(1, 40)
    m = random.randint(0, 120)
    edges = [(random.randrange(n), random.randrange(n),
              random.choice([0, 1, 2, 3, random.getrandbits(62)]))
             for _ in range(m)]
    inp = f"{n} {m}\n" + "".join(f"{u} {v} {w}\n" for u, v, w in edges)
    assert run(inp.encode()) == f"{ref(n, edges)}\n", trial

# Timing at the brief's ceiling shape: 50k vertices / 100k edges.
n, edges = 50000, [(i, i + 1, random.getrandbits(62)) for i in range(n - 1)]
edges += [(random.randrange(n), random.randrange(n), random.getrandbits(62))
          for _ in range(100000 - len(edges))]
random.shuffle(edges)
inp = (f"{n} {len(edges)}\n" +
       "".join(f"{u} {v} {w}\n" for u, v, w in edges)).encode()
t0 = time.perf_counter(); out = run(inp); dt = time.perf_counter() - t0
assert out == f"{ref(n, edges)}\n"
print(f"ok: kit examples + 200 fuzz graphs; 50k/100k ceiling in {dt:.2f}s")
