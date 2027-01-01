# Idea: run[i][j] is the length of the common run ending at nums1[i - 1] and
# nums2[j - 1]: one more than run[i - 1][j - 1] if they match, else 0.
# Time: O(m * n), Space: O(n) for one row


def find_length(nums1: list[int], nums2: list[int]) -> int:
    best = 0
    prev = [0] * (len(nums2) + 1)
    for a in nums1:
        cur = [0] * (len(nums2) + 1)
        for j, b in enumerate(nums2, 1):
            if a == b:
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
        prev = cur
    return best


if __name__ == "__main__":
    import random

    assert find_length([1, 2, 3, 2, 1], [3, 2, 1, 4, 7]) == 3
    assert find_length([0, 0, 0, 0, 0], [0, 0, 0, 0, 0]) == 5
    assert find_length([1, 2], [3, 4]) == 0
    rng = random.Random(718)
    for _ in range(300):
        a = [rng.randint(0, 2) for _ in range(rng.randint(1, 8))]
        b = [rng.randint(0, 2) for _ in range(rng.randint(1, 8))]
        subs = {tuple(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a) + 1)}
        expected = max(
            (j - i for i in range(len(b)) for j in range(i + 1, len(b) + 1)
             if tuple(b[i:j]) in subs), default=0,
        )
        assert find_length(a, b) == expected, (a, b)
    print("All tests passed.")
