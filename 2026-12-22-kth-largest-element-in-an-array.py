"""LeetCode #215 — Kth Largest Element in an Array (Medium)

Return the kth largest element of an unsorted array. Duplicates count
separately: it is the kth element in sorted order, not the kth distinct one.

Idea (min-heap of size k):
    Keep the k largest numbers seen so far in a min-heap, so the smallest of
    them is on top. A new number matters only if it is larger than the top, and
    then it replaces it. After the whole array, the top is the kth largest.

Complexity:
    Time  O(n log k) — at most one heap operation of O(log k) per number.
    Space O(k) — the heap.
"""

import heapq


def find_kth_largest(nums: list[int], k: int) -> int:
    heap = nums[:k]
    heapq.heapify(heap)
    for i in range(k, len(nums)):
        if nums[i] > heap[0]:
            heapq.heapreplace(heap, nums[i])
    return heap[0]


if __name__ == "__main__":
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4  # duplicates count
    assert find_kth_largest([1], 1) == 1
    assert find_kth_largest([7, 7, 7], 2) == 7
    assert find_kth_largest([-1, -5, -3], 3) == -5  # k = n gives the minimum
    print("All tests passed.")
