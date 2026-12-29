# Idea: a letter appears in the answer as many times as its smallest count over
# all words, so intersect the Counters (& keeps the minimum of each count).
# Time: O(n * L) for n words of length L, Space: O(1) (26 letters)

from collections import Counter


def common_chars(words: list[str]) -> list[str]:
    common = Counter(words[0])
    for word in words[1:]:
        common &= Counter(word)
    return list(common.elements())


if __name__ == "__main__":
    assert sorted(common_chars(["bella", "label", "roller"])) == ["e", "l", "l"]
    assert sorted(common_chars(["cool", "lock", "cook"])) == ["c", "o"]
    assert common_chars(["abc", "def"]) == []
    assert sorted(common_chars(["aab"])) == ["a", "a", "b"]
    print("All tests passed.")
