# Idea: the duplicate is the extra amount in sum(nums) over sum(set(nums)); the
# missing number is what 1 + ... + n has over sum(set(nums)).
# Time: O(n), Space: O(n)


def find_error_nums(nums: list[int]) -> list[int]:
    n = len(nums)
    unique_sum = sum(set(nums))
    return [sum(nums) - unique_sum, n * (n + 1) // 2 - unique_sum]


if __name__ == "__main__":
    import random

    assert find_error_nums([1, 2, 2, 4]) == [2, 3]
    assert find_error_nums([1, 1]) == [1, 2]
    assert find_error_nums([2, 2]) == [2, 1]
    rng = random.Random(645)
    for _ in range(300):
        n = rng.randint(2, 12)
        missing, dup = rng.sample(range(1, n + 1), 2)
        nums = [x for x in range(1, n + 1) if x != missing] + [dup]
        rng.shuffle(nums)
        assert find_error_nums(nums) == [dup, missing], nums
    print("All tests passed.")
