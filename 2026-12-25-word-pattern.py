"""LeetCode #290 — Word Pattern (Easy)

Return True if s follows pattern: each letter maps to exactly one word and
each word to exactly one letter.

Idea (count distinct letters, words and pairs):
    Pair every letter with its word. The mapping is one-to-one exactly when
    the number of distinct letters, the number of distinct words and the
    number of distinct (letter, word) pairs are all equal. If a letter had two
    words, there would be more pairs than letters; if two letters shared a
    word, there would be more pairs than words. The lengths must match too.

Complexity:
    Time  O(n) — n is the length of s.
    Space O(n) — the sets of words and pairs.
"""


def word_pattern(pattern: str, s: str) -> bool:
    words = s.split()
    if len(words) != len(pattern):
        return False
    return len(set(pattern)) == len(set(words)) == len(set(zip(pattern, words)))


if __name__ == "__main__":
    assert word_pattern("abba", "dog cat cat dog") is True
    assert word_pattern("abba", "dog cat cat fish") is False
    assert word_pattern("aaaa", "dog cat cat dog") is False  # a has many words
    assert word_pattern("abba", "dog dog dog dog") is False  # two letters, one word
    assert word_pattern("a", "dog") is True
    assert word_pattern("aaa", "aa aa aa aa") is False  # lengths differ
    print("All tests passed.")
