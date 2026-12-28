# Idea: pick k distinct digits 1..9 in increasing order; stop a branch once the
# next digit is larger than what is left to reach n.
# Time: O(C(9, k) * k), Space: O(k)


def combination_sum3(k: int, n: int) -> list[list[int]]:
    result = []

    def backtrack(start, remaining, path):
        if len(path) == k:
            if remaining == 0:
                result.append(path[:])
            return
        for d in range(start, 10):
            if d > remaining:
                break
            path.append(d)
            backtrack(d + 1, remaining - d, path)
            path.pop()

    backtrack(1, n, [])
    return result


if __name__ == "__main__":
    from itertools import combinations

    assert combination_sum3(3, 7) == [[1, 2, 4]]
    assert combination_sum3(3, 9) == [[1, 2, 6], [1, 3, 5], [2, 3, 4]]
    assert combination_sum3(4, 1) == []
    for k in range(1, 10):
        for n in range(1, 46):
            expected = [list(c) for c in combinations(range(1, 10), k) if sum(c) == n]
            assert combination_sum3(k, n) == expected, (k, n)
    print("All tests passed.")
