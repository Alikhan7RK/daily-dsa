# Idea: turn each word into a list of its letters' ranks in the alien order;
# the words are sorted exactly when those lists are in ascending order.
# Time: O(total length), Space: O(total length)


def is_alien_sorted(words: list[str], order: str) -> bool:
    rank = {ch: i for i, ch in enumerate(order)}
    keys = [[rank[ch] for ch in word] for word in words]
    return all(a <= b for a, b in zip(keys, keys[1:]))


if __name__ == "__main__":
    assert is_alien_sorted(["hello", "leetcode"], "hlabcdefgijkmnopqrstuvwxyz") is True
    assert is_alien_sorted(["word", "world", "row"], "worldabcefghijkmnpqstuvxyz") is False
    assert is_alien_sorted(["apple", "app"], "abcdefghijklmnopqrstuvwxyz") is False  # prefix
    assert is_alien_sorted(["a"], "zyxwvutsrqponmlkjihgfedcba") is True
    print("All tests passed.")
