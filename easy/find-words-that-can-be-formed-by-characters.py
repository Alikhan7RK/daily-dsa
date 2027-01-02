# Idea: a word can be built when chars has at least as many of each letter as
# the word needs; add up the lengths of those words.
# Time: O(total length), Space: O(1) (26 letters)

from collections import Counter


def count_characters(words: list[str], chars: str) -> int:
    have = Counter(chars)
    return sum(len(w) for w in words if not Counter(w) - have)


if __name__ == "__main__":
    assert count_characters(["cat", "bt", "hat", "tree"], "atach") == 6
    assert count_characters(["hello", "world", "leetcode"], "welldonehoneyr") == 10
    assert count_characters(["aa"], "a") == 0  # not enough copies
    print("All tests passed.")
