# Idea: the graph has no cycles, so a plain DFS from node 0 that extends the
# current path never loops; every time it reaches n - 1, record the path.
# Time: O(2^n * n) (the number of paths can be exponential), Space: O(n)


def all_paths_source_target(graph: list[list[int]]) -> list[list[int]]:
    target = len(graph) - 1
    paths = []

    def dfs(node, path):
        if node == target:
            paths.append(path[:])
            return
        for nxt in graph[node]:
            path.append(nxt)
            dfs(nxt, path)
            path.pop()

    dfs(0, [0])
    return paths


if __name__ == "__main__":
    assert all_paths_source_target([[1, 2], [3], [3], []]) == [[0, 1, 3], [0, 2, 3]]
    assert sorted(all_paths_source_target([[4, 3, 1], [3, 2, 4], [3], [4], []])) == sorted([
        [0, 4], [0, 3, 4], [0, 1, 3, 4], [0, 1, 2, 3, 4], [0, 1, 4]
    ])
    full = [[j for j in range(i + 1, 6)] for i in range(6)]
    assert len(all_paths_source_target(full)) == 2**4  # every subset of the middle
    print("All tests passed.")
