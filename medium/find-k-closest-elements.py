# Idea: the answer is a window of k neighbours. Binary search its start: if x
# is closer to arr[mid + k] than to arr[mid], the window must move right.
# Time: O(log(n - k) + k), Space: O(1) apart from the result


def find_closest_elements(arr: list[int], k: int, x: int) -> list[int]:
    lo, hi = 0, len(arr) - k
    while lo < hi:
        mid = (lo + hi) // 2
        if x - arr[mid] > arr[mid + k] - x:
            lo = mid + 1
        else:
            hi = mid
    return arr[lo:lo + k]


if __name__ == "__main__":
    import random

    assert find_closest_elements([1, 2, 3, 4, 5], 4, 3) == [1, 2, 3, 4]
    assert find_closest_elements([1, 1, 2, 3, 4, 5], 4, -1) == [1, 1, 2, 3]
    assert find_closest_elements([1, 3], 1, 2) == [1]  # tie: smaller value
    rng = random.Random(658)
    for _ in range(500):
        arr = sorted(rng.randint(-10, 10) for _ in range(rng.randint(1, 10)))
        k = rng.randint(1, len(arr))
        x = rng.randint(-12, 12)
        expected = sorted(sorted(arr, key=lambda v: (abs(v - x), v))[:k])
        assert find_closest_elements(arr, k, x) == expected, (arr, k, x)
    print("All tests passed.")
