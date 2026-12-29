# Idea: count 1 as +1 and 0 as -1; equal 0s and 1s means the running balance
# repeats, so keep each balance's first index and measure back to it.
# Time: O(n), Space: O(n)


def find_max_length(nums: list[int]) -> int:
    first_seen = {0: -1}
    balance = best = 0
    for i, x in enumerate(nums):
        balance += 1 if x else -1
        if balance in first_seen:
            best = max(best, i - first_seen[balance])
        else:
            first_seen[balance] = i
    return best


if __name__ == "__main__":
    import random

    assert find_max_length([0, 1]) == 2
    assert find_max_length([0, 1, 0]) == 2
    assert find_max_length([0, 1, 1, 1, 1, 1, 0, 0, 0]) == 6
    assert find_max_length([1, 1, 1]) == 0
    rng = random.Random(525)
    for _ in range(300):
        nums = [rng.randint(0, 1) for _ in range(rng.randint(1, 12))]
        expected = max(
            (j - i for i in range(len(nums)) for j in range(i + 1, len(nums) + 1)
             if 2 * sum(nums[i:j]) == j - i),
            default=0,
        )
        assert find_max_length(nums) == expected, nums
    print("All tests passed.")
