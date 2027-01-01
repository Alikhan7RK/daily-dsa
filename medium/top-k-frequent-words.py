# Idea: count the words, then take the k smallest by (-count, word): most
# frequent first, and alphabetical order breaks ties.
# Time: O(n log k), Space: O(n)

import heapq
from collections import Counter


def top_k_frequent(words: list[str], k: int) -> list[str]:
    counts = Counter(words)
    return heapq.nsmallest(k, counts, key=lambda w: (-counts[w], w))


if __name__ == "__main__":
    assert top_k_frequent(["i", "love", "leetcode", "i", "love", "coding"], 2) == ["i", "love"]
    assert top_k_frequent(
        ["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 4
    ) == ["the", "is", "sunny", "day"]
    assert top_k_frequent(["b", "a", "c"], 2) == ["a", "b"]  # ties: alphabetical
    print("All tests passed.")
