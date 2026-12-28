# Idea: walk both lists as one stream of characters each, without joining them,
# and compare the streams character by character.
# Time: O(n), Space: O(1)

from itertools import chain, zip_longest


def array_strings_are_equal(word1: list[str], word2: list[str]) -> bool:
    missing = object()
    pairs = zip_longest(chain.from_iterable(word1), chain.from_iterable(word2), fillvalue=missing)
    return all(a == b for a, b in pairs)


if __name__ == "__main__":
    assert array_strings_are_equal(["ab", "c"], ["a", "bc"]) is True
    assert array_strings_are_equal(["a", "cb"], ["ab", "c"]) is False
    assert array_strings_are_equal(["abc", "d", "defg"], ["abcddefg"]) is True
    assert array_strings_are_equal(["ab"], ["abc"]) is False  # one is a prefix
    assert array_strings_are_equal([""], [""]) is True
    print("All tests passed.")
