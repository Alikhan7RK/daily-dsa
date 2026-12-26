"""LeetCode #189 — Rotate Array (Medium)

Rotate nums to the right by k steps, in place.

Idea (three reversals):
    Rotating right by k moves the last k values to the front. Reverse the
    whole list: the last k values are now at the front, but backwards, and so
    is the rest. Reversing the first k and then the remaining n - k puts both
    parts back in order. Use k % n, since n steps is a full turn.

Complexity:
    Time  O(n) — each value is swapped about twice.
    Space O(1) — in place.
"""


def rotate(nums: list[int], k: int) -> None:
    n = len(nums)
    if n == 0:
        return
    k %= n

    def reverse(lo, hi):
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)


def rotated(nums, k):
    nums = nums[:]
    rotate(nums, k)
    return nums


if __name__ == "__main__":
    assert rotated([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
    assert rotated([-1, -100, 3, 99], 2) == [3, 99, -1, -100]
    assert rotated([1, 2], 3) == [2, 1]  # k larger than n
    assert rotated([1], 0) == [1]
    assert rotated([], 5) == []
    for n in range(1, 8):
        for k in range(0, 20):
            vals = list(range(n))
            assert rotated(vals, k) == [vals[(i - k) % n] for i in range(n)], (n, k)
    print("All tests passed.")
