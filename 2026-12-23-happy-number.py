"""LeetCode #202 — Happy Number (Easy)

Repeatedly replace n with the sum of the squares of its digits. n is happy if
this reaches 1; otherwise it loops forever in a cycle that does not contain 1.

Idea (Floyd cycle detection):
    The sequence either reaches 1 (and stays there, since 1 -> 1) or enters a
    cycle. Run a slow pointer one step at a time and a fast pointer two steps
    at a time, like detecting a cycle in a linked list. They must meet; n is
    happy exactly when they meet at 1. No set of seen numbers is needed.

Complexity:
    Time  O(log n) — the first step shrinks n to a number with about 3 digits,
          and from there the cycle is short.
    Space O(1).
"""


def digit_square_sum(x: int) -> int:
    total = 0
    while x:
        x, digit = divmod(x, 10)
        total += digit * digit
    return total


def is_happy(n: int) -> bool:
    slow, fast = n, digit_square_sum(n)
    while fast != 1 and slow != fast:
        slow = digit_square_sum(slow)
        fast = digit_square_sum(digit_square_sum(fast))
    return fast == 1


if __name__ == "__main__":
    assert is_happy(19) is True  # 19 -> 82 -> 68 -> 100 -> 1
    assert is_happy(2) is False
    assert is_happy(1) is True
    assert is_happy(7) is True  # 7 -> 49 -> 97 -> 130 -> 10 -> 1
    assert is_happy(4) is False  # 4 is in the unhappy cycle
    print("All tests passed.")
