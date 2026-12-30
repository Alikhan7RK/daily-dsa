# Idea: values are 1..n, so value v can mark index v - 1 by making it negative.
# Meeting an index that is already negative means v was seen before.
# Time: O(n), Space: O(1) besides the output (the copy here keeps input intact)


def find_duplicates(nums: list[int]) -> list[int]:
    nums = nums[:]
    result = []
    for x in nums:
        i = abs(x) - 1
        if nums[i] < 0:
            result.append(abs(x))
        else:
            nums[i] = -nums[i]
    return result


if __name__ == "__main__":
    import random
    from collections import Counter

    assert sorted(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1])) == [2, 3]
    assert find_duplicates([1, 1, 2]) == [1]
    assert find_duplicates([1]) == []
    rng = random.Random(442)
    for _ in range(300):
        n = rng.randint(1, 12)
        values = list(range(1, n + 1))
        rng.shuffle(values)
        dups = values[:rng.randint(0, n // 2)]
        nums = (values[len(dups):] + dups * 2)[:n]
        rng.shuffle(nums)
        expected = sorted(v for v, c in Counter(nums).items() if c == 2)
        assert sorted(find_duplicates(nums)) == expected, nums
    print("All tests passed.")
