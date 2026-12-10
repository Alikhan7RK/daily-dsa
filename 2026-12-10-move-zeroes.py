"""LeetCode #283 — Move Zeroes (Easy)

Move all 0s to the end of the list in place, keeping the relative order of
the non-zero elements.

Idea (two pointers):
    Keep a write pointer marking where the next non-zero value belongs. Scan
    the list; each time a non-zero value appears, swap it into the write
    position and advance the pointer. Zeros naturally drift to the back.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — swaps happen in place.
"""


def move_zeroes(nums: list[int]) -> None:
    write = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[write], nums[i] = nums[i], nums[write]
            write += 1


def moved(nums):
    move_zeroes(nums)
    return nums


if __name__ == "__main__":
    assert moved([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert moved([0]) == [0]
    assert moved([]) == []
    assert moved([1, 2, 3]) == [1, 2, 3]
    assert moved([0, 0, 1]) == [1, 0, 0]
    print("All tests passed.")
