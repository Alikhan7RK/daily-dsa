# Idea: swapping x (Alice) for y (Bob) evens the totals when y = x + (sb - sa)/2.
# Put Bob's boxes in a set and look for that y for each of Alice's boxes.
# Time: O(n + m), Space: O(m)


def fair_candy_swap(alice: list[int], bob: list[int]) -> list[int]:
    delta = (sum(bob) - sum(alice)) // 2
    bob_sizes = set(bob)
    for x in alice:
        if x + delta in bob_sizes:
            return [x, x + delta]
    return []


if __name__ == "__main__":
    for a, b in ([[1, 1], [2, 2]], [[1, 2], [2, 3]], [[2], [1, 3]], [[1, 2, 5], [2, 4]]):
        x, y = fair_candy_swap(a, b)
        assert x in a and y in b and sum(a) - x + y == sum(b) - y + x, (a, b)
    assert fair_candy_swap([1, 2, 5], [2, 4]) == [5, 4]
    print("All tests passed.")
