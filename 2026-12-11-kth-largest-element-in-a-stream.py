"""LeetCode #703 — Kth Largest Element in a Stream (Easy)

Build a class that, after each added number, returns the k-th largest value
seen so far.

Idea (min-heap of size k):
    Keep only the k largest values in a min-heap. Its smallest element, at
    the root, is then exactly the k-th largest overall. Adding a number pushes
    it and, if the heap grows past k, pops the smallest.

Complexity:
    Time  O(log k) per add (O(n log k) to build from n initial values).
    Space O(k) — the heap.
"""

import heapq


class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]


if __name__ == "__main__":
    kth = KthLargest(3, [4, 5, 8, 2])
    assert [kth.add(v) for v in [3, 5, 10, 9, 4]] == [4, 5, 5, 8, 8]

    kth = KthLargest(1, [])                  # starts empty
    assert [kth.add(v) for v in [-3, -2, -4, 0, 4]] == [-3, -2, -2, 0, 4]

    kth = KthLargest(2, [0])                 # fewer than k at start
    assert kth.add(-1) == -1 and kth.add(1) == 0

    kth = KthLargest(2, [7, 7, 7])           # duplicates
    assert kth.add(7) == 7
    print("All tests passed.")
