"""Fastest multi-source Dijkstra over every map in /input/<id>.in.

Reads the only file in /input, writes /output/<id>.out with one line per
map: reachable-node count and sum of shortest distances from any hub.
Edges are packed as (v << 20) | w (w <= 1_000_000 < 2**20) and heap
entries as (distance << 13) | node (node < 5000 < 8192), so both the
adjacency lists and the heap hold plain ints.
"""

import os
from heapq import heappop, heappush


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        edges = nums[pos:pos + 3 * m]
        pos += 3 * m
        adj = [[] for _ in range(n)]
        for u, v, w in zip(edges[::3], edges[1::3], edges[2::3]):
            adj[u].append((v << 20) | w)
        dist = [1 << 62] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        count = 0
        total = 0
        pop = heappop
        push = heappush
        while heap:
            key = pop(heap)
            node = key & 8191
            d = key >> 13
            if d != dist[node]:
                continue
            count += 1
            total += d
            for code in adj[node]:
                v = code >> 20
                nd = d + (code & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main() -> None:
    name = os.listdir("/input")[0]
    with open(f"/input/{name}", "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(f"/output/{stem}.out", "w", encoding="utf-8") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
