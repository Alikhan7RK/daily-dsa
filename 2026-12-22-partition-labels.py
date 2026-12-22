"""LeetCode #763 — Partition Labels (Medium)

Split s into as many parts as possible so that each letter appears in at most
one part. Return the sizes of the parts, in order.

Idea (greedy by last occurrence):
    A part that contains a letter must reach at least to the last occurrence of
    that letter. Record the last index of every letter, then scan and extend the
    end of the current part to the farthest last index seen in it. When the scan
    arrives at that end, no letter inside appears later, so the part is closed.

Complexity:
    Time  O(n) — one pass to record last indices and one to split.
    Space O(1) — at most 26 letters in the map, not counting the output.
"""


def partition_labels(s: str) -> list[int]:
    last = {ch: i for i, ch in enumerate(s)}
    sizes = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


if __name__ == "__main__":
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert partition_labels("eccbbbbdec") == [10]
    assert partition_labels("abc") == [1, 1, 1]  # all letters differ
    assert partition_labels("aaaa") == [4]
    assert partition_labels("a") == [1]
    print("All tests passed.")
