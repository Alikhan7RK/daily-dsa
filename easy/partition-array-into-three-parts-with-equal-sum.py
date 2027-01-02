# Idea: each part must sum to total / 3. Walk the list and cut every time the
# running sum reaches that; two cuts with a non-empty rest after them suffice.
# Time: O(n), Space: O(1)


def can_three_parts_equal_sum(arr: list[int]) -> bool:
    total = sum(arr)
    if total % 3:
        return False
    target, running, parts = total // 3, 0, 0
    for i, x in enumerate(arr):
        running += x
        if running == target:
            parts += 1
            running = 0
            if parts == 2 and i < len(arr) - 1:
                return True
    return False


if __name__ == "__main__":
    import random

    assert can_three_parts_equal_sum([0, 2, 1, -6, 6, -7, 9, 1, 2, 0, 1]) is True
    assert can_three_parts_equal_sum([0, 2, 1, -6, 6, 7, 9, -1, 2, 0, 1]) is False
    assert can_three_parts_equal_sum([3, 3, 6, 5, -2, 2, 5, 1, -9, 4]) is True
    assert can_three_parts_equal_sum([1, -1, 1, -1]) is False
    rng = random.Random(1013)
    for _ in range(500):
        arr = [rng.randint(-3, 3) for _ in range(rng.randint(3, 8))]
        expected = any(
            sum(arr[:i]) == sum(arr[i:j]) == sum(arr[j:])
            for i in range(1, len(arr)) for j in range(i + 1, len(arr))
        )
        assert can_three_parts_equal_sum(arr) == expected, arr
    print("All tests passed.")
