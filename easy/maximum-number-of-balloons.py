# Idea: count the letters of text; each "balloon" needs b, a, n once and l, o
# twice, so the answer is the smallest of count // need over those letters.
# Time: O(n), Space: O(1)

from collections import Counter


def max_number_of_balloons(text: str) -> int:
    have = Counter(text)
    need = Counter("balloon")
    return min(have[ch] // count for ch, count in need.items())


if __name__ == "__main__":
    assert max_number_of_balloons("nlaebolko") == 1
    assert max_number_of_balloons("loonbalxballpoon") == 2
    assert max_number_of_balloons("leetcode") == 0
    assert max_number_of_balloons("balon") == 0  # needs two l and two o
    assert max_number_of_balloons("balloon" * 5 + "bbb") == 5
    print("All tests passed.")
