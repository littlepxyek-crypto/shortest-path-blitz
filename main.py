"""Shortest Path Blitz — exact single-source shortest paths, grouped by source.

Reads the one case file in /input and writes answers to /output.
For every distinct query source, one Dijkstra search (binary heap,
exact Python integers) settles that source's distinct targets and
stops as soon as they are all settled. Distances live in a flat
array guarded by a generation stamp, so starting a new source costs
nothing per node. Edges are stored as flat CSR arrays.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    name = None
    for entry in sorted(os.listdir(in_dir)):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    answers = ["-1"] * q

    # Group query targets by source, remembering positions; a target
    # asked twice from one source is searched once.
    by_source = {}
    base = 3 + 3 * m
    for i in range(q):
        s = nums[base + 2 * i]
        t = nums[base + 2 * i + 1]
        if s == t:
            answers[i] = "0"
            continue
        bucket = by_source.get(s)
        if bucket is None:
            by_source[s] = {t: [i]}
        else:
            slot = bucket.get(t)
            if slot is None:
                bucket[t] = [i]
            else:
                slot.append(i)

    if m and by_source:
        # CSR adjacency: offsets, then flat edge targets and weights.
        start = [0] * (n + 1)
        p = 3
        for _ in range(m):
            start[nums[p] + 1] += 1
            p += 3
        for i in range(n):
            start[i + 1] += start[i]
        eto = [0] * m
        ew = [0] * m
        cursor = start[:-1]
        p = 3
        for _ in range(m):
            u = nums[p]
            j = cursor[u]
            eto[j] = nums[p + 1]
            ew[j] = nums[p + 2]
            cursor[u] = j + 1
            p += 3

        dist = [0] * n
        stamp = [0] * n
        gen = 0
        for s, targets in by_source.items():
            gen += 1
            remaining = len(targets)
            dist[s] = 0
            stamp[s] = gen
            heap = [(0, s)]
            while heap:
                d, v = heappop(heap)
                if stamp[v] != gen or d != dist[v]:
                    continue
                if v in targets:
                    remaining -= 1
                    if not remaining:
                        break
                lo = start[v]
                hi = start[v + 1]
                for j in range(lo, hi):
                    to = eto[j]
                    nd = d + ew[j]
                    if stamp[to] != gen:
                        stamp[to] = gen
                        dist[to] = nd
                        heappush(heap, (nd, to))
                    elif nd < dist[to]:
                        dist[to] = nd
                        heappush(heap, (nd, to))
            for t, positions in targets.items():
                if stamp[t] == gen:
                    text = str(dist[t])
                    for pos in positions:
                        answers[pos] = text

    out_path = os.path.join("/output", name[:-3] + ".out")
    with open(out_path, "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()
