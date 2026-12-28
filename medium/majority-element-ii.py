# Idea: at most two values can appear more than n/3 times. Keep two candidates
# with counts, cancelling three different values at a time, then recount both.
# Time: O(n), Space: O(1)


def majority_element(nums: list[int]) -> list[int]:
    a, b, count_a, count_b = None, None, 0, 0
    for x in nums:
        if x == a:
            count_a += 1
        elif x == b:
            count_b += 1
        elif count_a == 0:
            a, count_a = x, 1
        elif count_b == 0:
            b, count_b = x, 1
        else:
            count_a -= 1
            count_b -= 1
    return [c for c in (a, b) if c is not None and nums.count(c) > len(nums) // 3]


if __name__ == "__main__":
    import random
    from collections import Counter

    assert majority_element([3, 2, 3]) == [3]
    assert majority_element([1]) == [1]
    assert sorted(majority_element([1, 2])) == [1, 2]
    assert majority_element([1, 2, 3]) == []
    rng = random.Random(229)
    for _ in range(500):
        nums = [rng.randint(0, 3) for _ in range(rng.randint(1, 12))]
        expected = sorted(v for v, c in Counter(nums).items() if c > len(nums) // 3)
        assert sorted(majority_element(nums)) == expected, nums
    print("All tests passed.")
