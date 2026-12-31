# Idea: start with every city as its own group and union each connected pair;
# each union of two different groups removes one province.
# Time: O(n^2 * a(n)), Space: O(n)


def find_circle_num(is_connected: list[list[int]]) -> int:
    n = len(is_connected)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    provinces = n
    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j]:
                a, b = find(i), find(j)
                if a != b:
                    parent[a] = b
                    provinces -= 1
    return provinces


if __name__ == "__main__":
    assert find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
    assert find_circle_num([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3
    assert find_circle_num([[1]]) == 1
    chain = [[1 if abs(i - j) <= 1 else 0 for j in range(6)] for i in range(6)]
    assert find_circle_num(chain) == 1  # connected through a chain
    print("All tests passed.")
