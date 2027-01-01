# Idea: a list is monotonic if it never goes down or never goes up. Track both
# possibilities while comparing neighbours.
# Time: O(n), Space: O(1)


def is_monotonic(nums: list[int]) -> bool:
    rising = falling = True
    for a, b in zip(nums, nums[1:]):
        if b < a:
            rising = False
        if b > a:
            falling = False
    return rising or falling


if __name__ == "__main__":
    assert is_monotonic([1, 2, 2, 3]) is True
    assert is_monotonic([6, 5, 4, 4]) is True
    assert is_monotonic([1, 3, 2]) is False
    assert is_monotonic([5]) is True
    assert is_monotonic([2, 2, 2]) is True
    print("All tests passed.")
