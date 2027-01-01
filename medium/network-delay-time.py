# Idea: the signal reaches each node along its shortest path, so run Dijkstra
# from k. The answer is the largest distance, or -1 if some node is unreached.
# Time: O(E log V), Space: O(V + E)

import heapq
from collections import defaultdict


def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    dist = {}
    heap = [(0, k)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = d
        for nxt, w in graph[node]:
            if nxt not in dist:
                heapq.heappush(heap, (d + w, nxt))
    return max(dist.values()) if len(dist) == n else -1


def bellman_ford(times, n, k):
    dist = [float("inf")] * (n + 1)
    dist[k] = 0
    for _ in range(n - 1):
        for u, v, w in times:
            dist[v] = min(dist[v], dist[u] + w)
    best = max(dist[1:])
    return best if best < float("inf") else -1


if __name__ == "__main__":
    import random

    assert network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
    assert network_delay_time([[1, 2, 1]], 2, 1) == 1
    assert network_delay_time([[1, 2, 1]], 2, 2) == -1
    rng = random.Random(743)
    for _ in range(300):
        n = rng.randint(1, 6)
        times = [[rng.randint(1, n), rng.randint(1, n), rng.randint(0, 9)]
                 for _ in range(rng.randint(0, 12))]
        times = [t for t in times if t[0] != t[1]]
        k = rng.randint(1, n)
        assert network_delay_time(times, n, k) == bellman_ford(times, n, k), (times, n, k)
    print("All tests passed.")
