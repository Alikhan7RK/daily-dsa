# Idea: sort, then fix the largest side c. If a + b > c for the pair at lo and
# hi, every lo..hi-1 works with hi too: add hi - lo and move hi; else move lo.
# Time: O(n^2), Space: O(n) for the sorted copy


def triangle_number(nums: list[int]) -> int:
    s = sorted(nums)
    count = 0
    for k in range(len(s) - 1, 1, -1):
        lo, hi = 0, k - 1
        while lo < hi:
            if s[lo] + s[hi] > s[k]:
                count += hi - lo
                hi -= 1
            else:
                lo += 1
    return count


if __name__ == "__main__":
    import random
    from itertools import combinations

    assert triangle_number([2, 2, 3, 4]) == 3
    assert triangle_number([4, 2, 3, 4]) == 4
    assert triangle_number([0, 0, 0]) == 0  # zero sides are not triangles
    rng = random.Random(611)
    for _ in range(300):
        nums = [rng.randint(0, 8) for _ in range(rng.randint(0, 9))]
        expected = sum(
            a + b > c and a + c > b and b + c > a for a, b, c in combinations(nums, 3)
        )
        assert triangle_number(nums) == expected, nums
    print("All tests passed.")
