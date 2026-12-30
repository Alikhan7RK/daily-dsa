# Idea: a / b = k is an edge a -> b with weight k (and b -> a with 1/k). A query
# x / y is the product of weights along any path from x to y.
# Time: O(Q * (V + E)), Space: O(V + E)

from collections import defaultdict


def calc_equation(equations, values, queries) -> list[float]:
    graph = defaultdict(dict)
    for (a, b), k in zip(equations, values):
        graph[a][b] = k
        graph[b][a] = 1 / k

    def solve(x, y):
        if x not in graph or y not in graph:
            return -1.0
        stack, seen = [(x, 1.0)], {x}
        while stack:
            node, product = stack.pop()
            if node == y:
                return product
            for nxt, k in graph[node].items():
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, product * k))
        return -1.0

    return [solve(x, y) for x, y in queries]


if __name__ == "__main__":
    from math import isclose

    got = calc_equation(
        [["a", "b"], ["b", "c"]], [2.0, 3.0],
        [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]],
    )
    expected = [6.0, 0.5, -1.0, 1.0, -1.0]
    assert all(isclose(g, e) for g, e in zip(got, expected)), got
    got = calc_equation([["a", "b"], ["c", "d"]], [1.0, 1.0], [["a", "c"], ["b", "a"]])
    assert got == [-1.0, 1.0]  # not connected
    print("All tests passed.")
