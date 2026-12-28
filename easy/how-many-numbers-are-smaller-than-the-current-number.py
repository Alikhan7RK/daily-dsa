# Idea: values are 0..100, so count each value; the prefix sum of the counts
# below v is how many numbers are smaller than v.
# Time: O(n + k) for k = 101 possible values, Space: O(k)


def smaller_numbers_than_current(nums: list[int]) -> list[int]:
    counts = [0] * 102
    for x in nums:
        counts[x + 1] += 1
    for v in range(1, 102):
        counts[v] += counts[v - 1]  # counts[v] = how many values are < v
    return [counts[x] for x in nums]


if __name__ == "__main__":
    import random

    assert smaller_numbers_than_current([8, 1, 2, 2, 3]) == [4, 0, 1, 1, 3]
    assert smaller_numbers_than_current([6, 5, 4, 8]) == [2, 1, 0, 3]
    assert smaller_numbers_than_current([7, 7, 7, 7]) == [0, 0, 0, 0]
    assert smaller_numbers_than_current([0, 100]) == [0, 1]
    rng = random.Random(1365)
    for _ in range(200):
        nums = [rng.randint(0, 100) for _ in range(rng.randint(2, 20))]
        assert smaller_numbers_than_current(nums) == [sum(y < x for y in nums) for x in nums]
    print("All tests passed.")
