"""32 Road Networks: fastest Python shortest paths. handwritten dec17

Reads T weighted directed networks (from /input/<id>.in when present,
else stdin). Each map: 'N M S', a line of S hub indices, then M roads
'u v w' with non-negative w. Prints, per map, the reachable node
count and the sum of shortest distances from the nearest hub, via
multi-source Dijkstra with a binary heap. Standard library only.
"""

import heapq
import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    total_maps = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(total_maps):
        if pos + 2 >= len(nums):
            break
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        graph = [[] for _ in range(n)]
        for _ in range(m):
            if pos + 2 >= len(nums):
                break
            u, v, w = nums[pos], nums[pos + 1], nums[pos + 2]
            pos += 3
            if 0 <= u < n and 0 <= v < n:
                graph[u].append((v, w))
        dist = [-1] * n
        heap = []
        for hub in hubs:
            if 0 <= hub < n and dist[hub] != 0:
                dist[hub] = 0
                heap.append((0, hub))
        heapq.heapify(heap)
        push = heapq.heappush
        pop = heapq.heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in graph[u]:
                nd = d + w
                if dist[v] < 0 or nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        reachable = 0
        distance_sum = 0
        for d in dist:
            if d >= 0:
                reachable += 1
                distance_sum += d
        out_lines.append("%d %d" % (reachable, distance_sum))
    return "\n".join(out_lines) + ("\n" if out_lines else "")


def main():
    inputs = []
    if os.path.isdir("/input"):
        inputs = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if inputs:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        for name in inputs:
            with open(os.path.join("/input", name), "rb") as fh:
                answer = solve(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w",
                      encoding="utf-8") as fh:
                fh.write(answer)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()


# --- Pure graph/path helpers (handwritten dec18; not used by solve) ---
def build_adjacency(n, roads):
    """Adjacency list from (u, v, w) triples, dropping bad endpoints."""
    graph = [[] for _ in range(n)]
    for u, v, w in roads:
        if 0 <= u < n and 0 <= v < n:
            graph[u].append((v, w))
    return graph


def edge_count(graph):
    """Total directed roads stored in an adjacency list (0 if empty)."""
    return sum(len(neighbours) for neighbours in graph)


def reachable_nodes(dist):
    """Indices whose distance is known (non-negative)."""
    return [i for i, d in enumerate(dist) if d >= 0]


def farthest_node(dist):
    """(node, distance) of the farthest reachable node, or (-1, -1)."""
    best_node, best_dist = -1, -1
    for i, d in enumerate(dist):
        if d > best_dist:
            best_node, best_dist = i, d
    return best_node, best_dist
