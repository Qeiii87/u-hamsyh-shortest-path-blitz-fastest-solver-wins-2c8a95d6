"""Shortest Path Blitz: fastest single-source shortest path solver.

Reads one case from $MAKEFUN_INPUT_DIR/<id>.in (default /input) and writes
one answer per query to $MAKEFUN_OUTPUT_DIR/<id>.out (default /output).
Dijkstra with a binary heap, one run per distinct query source, stopping
as soon as every target asked from that source is settled. Exact integers
throughout; unreachable targets answer -1.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))
    by_src = {}
    for i in range(q):
        s = next(it)
        t = next(it)
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(i, t)]
        else:
            lst.append((i, t))
    ans = [0] * q
    dist = [INF] * n
    touched = []
    for s, qs in by_src.items():
        need = set()
        for _, t in qs:
            if t != s:
                need.add(t)
        if not need:
            continue
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in need:
                need.discard(u)
                if not need:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for i, t in qs:
            dt = dist[t]
            ans[i] = dt if dt != INF else -1
        for v in touched:
            dist[v] = INF
        del touched[:]
    return "\n".join(map(str, ans)) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    in_path = None
    case_id = None
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            case_id = name[:-3]
            break
    if in_path is None:
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    with open(in_path, "rb") as f:
        out = solve(f.read())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
