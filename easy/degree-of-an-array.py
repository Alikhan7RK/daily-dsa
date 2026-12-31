# Idea: the shortest subarray with the same degree must contain every copy of a
# most frequent value, so it spans from its first to its last occurrence.
# Time: O(n), Space: O(n)


def find_shortest_sub_array(nums: list[int]) -> int:
    first, last, count = {}, {}, {}
    for i, x in enumerate(nums):
        first.setdefault(x, i)
        last[x] = i
        count[x] = count.get(x, 0) + 1
    degree = max(count.values())
    return min(last[x] - first[x] + 1 for x in count if count[x] == degree)


if __name__ == "__main__":
    import random
    from collections import Counter

    assert find_shortest_sub_array([1, 2, 2, 3, 1]) == 2
    assert find_shortest_sub_array([1, 2, 2, 3, 1, 4, 2]) == 6
    assert find_shortest_sub_array([7]) == 1
    rng = random.Random(697)
    for _ in range(300):
        nums = [rng.randint(0, 4) for _ in range(rng.randint(1, 10))]
        degree = max(Counter(nums).values())
        expected = min(
            j - i for i in range(len(nums)) for j in range(i + 1, len(nums) + 1)
            if max(Counter(nums[i:j]).values()) == degree
        )
        assert find_shortest_sub_array(nums) == expected, nums
    print("All tests passed.")
