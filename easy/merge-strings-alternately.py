# Idea: take one character from each word in turn while both have characters
# left, then append whatever remains of the longer word.
# Time: O(n + m), Space: O(n + m) for the result


def merge_alternately(word1: str, word2: str) -> str:
    parts = []
    for a, b in zip(word1, word2):
        parts.append(a)
        parts.append(b)
    shorter = min(len(word1), len(word2))
    parts.append(word1[shorter:])
    parts.append(word2[shorter:])
    return "".join(parts)


if __name__ == "__main__":
    assert merge_alternately("abc", "pqr") == "apbqcr"
    assert merge_alternately("ab", "pqrs") == "apbqrs"
    assert merge_alternately("abcd", "pq") == "apbqcd"
    assert merge_alternately("a", "") == "a"
    print("All tests passed.")
