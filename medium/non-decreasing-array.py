# Idea: at the first drop nums[i] > nums[i + 1], lower nums[i] if nums[i - 1]
# allows it, else raise nums[i + 1]. A second drop means more than one change.
# Time: O(n), Space: O(n) for the working copy


def check_possibility(nums: list[int]) -> bool:
    nums = nums[:]
    changed = False
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            if changed:
                return False
            changed = True
            if i == 0 or nums[i - 1] <= nums[i + 1]:
                nums[i] = nums[i + 1]
            else:
                nums[i + 1] = nums[i]
    return True


def is_sorted(a):
    return all(x <= y for x, y in zip(a, a[1:]))


def brute_force(nums):
    if is_sorted(nums):
        return True
    values = set(nums) | {min(nums) - 1, max(nums) + 1}
    return any(is_sorted(nums[:i] + [v] + nums[i + 1:]) for i in range(len(nums)) for v in values)


if __name__ == "__main__":
    import random

    assert check_possibility([4, 2, 3]) is True
    assert check_possibility([4, 2, 1]) is False
    assert check_possibility([3, 4, 2, 3]) is False
    assert check_possibility([5, 7, 1, 8]) is True  # raise the 1
    rng = random.Random(665)
    for _ in range(500):
        nums = [rng.randint(0, 5) for _ in range(rng.randint(1, 7))]
        assert check_possibility(nums) == brute_force(nums), nums
    print("All tests passed.")
