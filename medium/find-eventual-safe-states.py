# Idea: terminal nodes are safe, and a node is safe once all its edges lead to
# safe nodes. Peel from the terminals backwards, counting unsafe edges per node.
# Time: O(V + E), Space: O(V + E)

from collections import deque


def eventual_safe_nodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)
    parents = [[] for _ in range(n)]
    out_left = [len(edges) for edges in graph]
    for u, edges in enumerate(graph):
        for v in edges:
            parents[v].append(u)
    queue = deque(u for u in range(n) if out_left[u] == 0)
    safe = [False] * n
    while queue:
        v = queue.popleft()
        safe[v] = True
        for u in parents[v]:
            out_left[u] -= 1
            if out_left[u] == 0:
                queue.append(u)
    return [u for u in range(n) if safe[u]]


if __name__ == "__main__":
    assert eventual_safe_nodes([[1, 2], [2, 3], [5], [0], [5], [], []]) == [2, 4, 5, 6]
    assert eventual_safe_nodes([[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]) == [4]
    assert eventual_safe_nodes([[]]) == [0]
    assert eventual_safe_nodes([[0]]) == []  # self-loop
    print("All tests passed.")
