"""LeetCode #14 — Longest Common Prefix (Easy)

Return the longest string that is a prefix of every string in the list, or ""
if there is none.

Idea (vertical scan):
    Compare the strings column by column, using the first string as the
    reference. At position i, every other string must be long enough and have
    the same character. The first column where that fails ends the prefix.

Complexity:
    Time  O(S) — S is the total number of characters; each is read at most once.
    Space O(1) — apart from the returned slice.
"""


def longest_common_prefix(strs: list[str]) -> str:
    if not strs:
        return ""
    first = strs[0]
    for i, ch in enumerate(first):
        for s in strs[1:]:
            if i >= len(s) or s[i] != ch:
                return first[:i]
    return first


if __name__ == "__main__":
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["a"]) == "a"
    assert longest_common_prefix(["ab", "a"]) == "a"  # a shorter string ends it
    assert longest_common_prefix(["", "abc"]) == ""
    assert longest_common_prefix(["same", "same"]) == "same"
    assert longest_common_prefix([]) == ""
    print("All tests passed.")
