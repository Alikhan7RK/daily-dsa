# Idea: for each index keep the longest increasing length ending there and how
# many ways reach it; a longer length resets the count, a tie adds to it.
# Time: O(n^2), Space: O(n)


def find_number_of_lis(nums: list[int]) -> int:
    n = len(nums)
    length, count = [1] * n, [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if length[j] + 1 > length[i]:
                    length[i], count[i] = length[j] + 1, count[j]
                elif length[j] + 1 == length[i]:
                    count[i] += count[j]
    best = max(length, default=0)
    return sum(c for size, c in zip(length, count) if size == best)


def brute_force(nums):
    from itertools import combinations

    for size in range(len(nums), 0, -1):
        found = sum(
            all(nums[a] < nums[b] for a, b in zip(idx, idx[1:]))
            for idx in combinations(range(len(nums)), size)
        )
        if found:
            return found
    return 0


if __name__ == "__main__":
    import random

    assert find_number_of_lis([1, 3, 5, 4, 7]) == 2
    assert find_number_of_lis([2, 2, 2, 2, 2]) == 5
    assert find_number_of_lis([1]) == 1
    rng = random.Random(673)
    for _ in range(200):
        nums = [rng.randint(0, 5) for _ in range(rng.randint(1, 9))]
        assert find_number_of_lis(nums) == brute_force(nums), nums
    print("All tests passed.")
