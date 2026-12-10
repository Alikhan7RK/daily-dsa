"""LeetCode #49 — Group Anagrams (Medium)

Group the strings that are anagrams of each other. Groups may be returned in
any order.

Idea (hash map keyed by letter counts):
    Two words are anagrams exactly when they have the same letter counts. Use
    a 26-slot count tuple as a dictionary key and append each word to the list
    under its key. Each list in the dictionary is one group.

Complexity:
    Time  O(n * k) — n words of length up to k; counting is linear per word.
    Space O(n * k) — the dictionary stores every word.
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


def normalize(groups):
    """Sort inside and across groups so results can be compared."""
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    assert normalize(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == [
        ["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert normalize(group_anagrams([""])) == [[""]]
    assert normalize(group_anagrams(["a"])) == [["a"]]
    assert normalize(group_anagrams([])) == []
    assert normalize(group_anagrams(["ab", "ba", "abc"])) == [["ab", "ba"], ["abc"]]
    print("All tests passed.")
