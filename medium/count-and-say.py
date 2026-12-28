# Idea: each term describes the previous one: for every run of equal digits,
# write the run length then the digit. Start from "1" and repeat n - 1 times.
# Time: O(n * L) for L the length of the longest term, Space: O(L)

from itertools import groupby


def count_and_say(n: int) -> str:
    term = "1"
    for _ in range(n - 1):
        term = "".join(f"{len(list(run))}{digit}" for digit, run in groupby(term))
    return term


if __name__ == "__main__":
    assert count_and_say(1) == "1"
    assert count_and_say(2) == "11"  # one 1
    assert count_and_say(3) == "21"  # two 1s
    assert count_and_say(4) == "1211"
    assert count_and_say(5) == "111221"
    assert count_and_say(8) == "1113213211"
    print("All tests passed.")
