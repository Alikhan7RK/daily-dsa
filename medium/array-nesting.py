# Idea: nums is a permutation, so following i -> nums[i] walks a cycle. Every
# cycle is walked once; mark visited slots and keep the longest cycle length.
# Time: O(n), Space: O(n) for the visited flags


def array_nesting(nums: list[int]) -> int:
    seen = [False] * len(nums)
    best = 0
    for start in range(len(nums)):
        length, i = 0, start
        while not seen[i]:
            seen[i] = True
            i = nums[i]
            length += 1
        best = max(best, length)
    return best


if __name__ == "__main__":
    import random

    assert array_nesting([5, 4, 0, 3, 1, 6, 2]) == 4
    assert array_nesting([0, 1, 2]) == 1
    assert array_nesting([1, 2, 0]) == 3
    rng = random.Random(565)
    for _ in range(300):
        nums = list(range(rng.randint(1, 10)))
        rng.shuffle(nums)
        expected = 0
        for k in range(len(nums)):
            seen, i = set(), k
            while i not in seen:
                seen.add(i)
                i = nums[i]
            expected = max(expected, len(seen))
        assert array_nesting(nums) == expected, nums
    print("All tests passed.")
