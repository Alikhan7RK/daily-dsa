"""LeetCode #56 — Merge Intervals (Medium)

Merge all overlapping intervals and return the resulting non-overlapping ones.
Intervals that only touch, such as [1, 4] and [4, 5], count as overlapping.

Idea (sort by start, then sweep):
    After sorting by start, an interval can only overlap the last merged one.
    If it starts no later than that one ends, extend the end to the larger of
    the two. Otherwise there is a gap, so it begins a new merged interval.

Complexity:
    Time  O(n log n) — the sort; the sweep is linear.
    Space O(n) — the sorted copy and the output.
"""


def merge(intervals: list[list[int]]) -> list[list[int]]:
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]  # touching ends
    assert merge([[1, 10], [2, 3]]) == [[1, 10]]  # one inside the other
    assert merge([[6, 8], [1, 2], [2, 4]]) == [[1, 4], [6, 8]]  # unsorted input
    assert merge([]) == []
    print("All tests passed.")
