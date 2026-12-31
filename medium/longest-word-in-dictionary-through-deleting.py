# Idea: a word can be formed by deleting letters exactly when it is a
# subsequence of s. Keep the longest such word, breaking ties alphabetically.
# Time: O(d * n) for d words and len(s) = n, Space: O(1)


def is_subsequence(word, s):
    it = iter(s)
    return all(ch in it for ch in word)


def find_longest_word(s: str, dictionary: list[str]) -> str:
    best = ""
    for word in dictionary:
        if (len(word), best) > (len(best), word) and is_subsequence(word, s):
            best = word
    return best


if __name__ == "__main__":
    assert find_longest_word("abpcplea", ["ale", "apple", "monkey", "plea"]) == "apple"
    assert find_longest_word("abpcplea", ["a", "b", "c"]) == "a"  # tie: smallest word
    assert find_longest_word("abc", ["d", "e"]) == ""
    assert find_longest_word("bab", ["ba", "ab", "a", "b"]) == "ab"
    print("All tests passed.")
