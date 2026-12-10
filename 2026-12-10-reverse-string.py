"""LeetCode #344 — Reverse String (Easy)

Reverse a list of characters in place with O(1) extra memory.

Idea (two pointers):
    Swap the first and last characters, then move both pointers one step
    inward and repeat. When the pointers meet in the middle, every character
    has been swapped into its mirrored position.

Complexity:
    Time  O(n) — n/2 swaps.
    Space O(1) — in place.
"""


def reverse_string(s: list[str]) -> None:
    i, j = 0, len(s) - 1
    while i < j:
        s[i], s[j] = s[j], s[i]
        i += 1
        j -= 1


def reversed_copy(chars):
    reverse_string(chars)
    return chars


if __name__ == "__main__":
    assert reversed_copy(list("hello")) == list("olleh")
    assert reversed_copy(list("Hannah")) == list("hannaH")
    assert reversed_copy([]) == []
    assert reversed_copy(["a"]) == ["a"]
    assert reversed_copy(list("ab")) == list("ba")
    print("All tests passed.")
