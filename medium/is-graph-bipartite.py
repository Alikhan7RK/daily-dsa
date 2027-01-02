# Idea: colour each uncoloured node and give its neighbours the other colour
# with a BFS. A neighbour that already has the same colour breaks bipartiteness.
# Time: O(V + E), Space: O(V)

from collections import deque


def is_bipartite(graph: list[list[int]]) -> bool:
    colour = [None] * len(graph)
    for start in range(len(graph)):
        if colour[start] is not None:
            continue
        colour[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in graph[node]:
                if colour[nxt] is None:
                    colour[nxt] = 1 - colour[node]
                    queue.append(nxt)
                elif colour[nxt] == colour[node]:
                    return False
    return True


if __name__ == "__main__":
    assert is_bipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]) is False
    assert is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]) is True
    assert is_bipartite([[], [2], [1]]) is True  # isolated node, two parts
    assert is_bipartite([[1], [0, 2], [1, 0]]) is False  # triangle
    print("All tests passed.")
