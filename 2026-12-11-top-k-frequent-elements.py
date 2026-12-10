"""LeetCode #347 — Top K Frequent Elements (Medium)

Return the k most frequent values in nums (the answer is unique; any order).

Idea (bucket sort by frequency):
    Count how often each value appears. A count can be at most n, so put each
    value into a bucket indexed by its count. Walking the buckets from the
    highest count down and collecting values until we have k gives the answer
    without a full sort.

Complexity:
    Time  O(n) — counting plus one pass over n + 1 buckets.
    Space O(n) — the counts and the buckets.
"""

from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    buckets = [[] for _ in range(len(nums) + 1)]
    for value, count in Counter(nums).items():
        buckets[count].append(value)
    result = []
    for count in range(len(buckets) - 1, 0, -1):
        for value in buckets[count]:
            result.append(value)
            if len(result) == k:
                return result
    return result


if __name__ == "__main__":
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert sorted(top_k_frequent([4, 4, -1, -1, -1, 2], 2)) == [-1, 4]
    assert sorted(top_k_frequent([5, 6, 7], 3)) == [5, 6, 7]
    assert top_k_frequent([3, 0, 1, 0], 1) == [0]
    print("All tests passed.")
