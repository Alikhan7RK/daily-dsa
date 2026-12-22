"""LeetCode #435 — Non-overlapping Intervals (Medium)

Return the minimum number of intervals to remove so that the rest do not
overlap. Intervals that only touch at an endpoint do not overlap.

Idea (greedy by earliest end):
    Removing as few as possible means keeping as many as possible. Sort by end
    and keep an interval whenever it starts at or after the end of the last one
    kept. Choosing the earliest end is safe because it leaves the most room for
    the intervals that follow.

Complexity:
    Time  O(n log n) — sorting; the scan after it is O(n).
    Space O(n) — the sorted copy.
"""

from math import inf


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    kept = 0
    last_end = -inf
    for start, end in sorted(intervals, key=lambda interval: interval[1]):
        if start >= last_end:
            kept += 1
            last_end = end
    return len(intervals) - kept


if __name__ == "__main__":
    assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert erase_overlap_intervals([[1, 2], [2, 3]]) == 0  # touching is fine
    # One long interval covers the three short ones, so only it is removed.
    assert erase_overlap_intervals([[1, 100], [1, 5], [10, 20], [30, 40]]) == 1
    assert erase_overlap_intervals([]) == 0
    print("All tests passed.")
