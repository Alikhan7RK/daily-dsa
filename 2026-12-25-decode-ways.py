"""LeetCode #91 — Decode Ways (Medium)

Letters are encoded as "1" -> A, ..., "26" -> Z. Return how many ways a
digit string can be decoded.

Idea (DP over one- and two-digit codes):
    Let ways[i] be the number of decodings of the first i digits. The last
    letter used either is one digit (valid unless it is "0") or two digits
    (valid when they form 10..26). So ways[i] = ways[i - 1] if the last digit
    is not 0, plus ways[i - 2] if the last two digits form 10..26. The empty
    prefix has exactly one decoding. Only two previous values are needed.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""


def num_decodings(s: str) -> int:
    two_back, one_back = 1, (0 if s[0] == "0" else 1)
    for i in range(2, len(s) + 1):
        current = 0
        if s[i - 1] != "0":
            current += one_back
        if 10 <= int(s[i - 2:i]) <= 26:
            current += two_back
        two_back, one_back = one_back, current
    return one_back


if __name__ == "__main__":
    assert num_decodings("12") == 2  # AB or L
    assert num_decodings("226") == 3  # BZ, VF, BBF
    assert num_decodings("06") == 0  # a leading 0 has no letter
    assert num_decodings("10") == 1
    assert num_decodings("2101") == 1  # only 2 10 1
    assert num_decodings("11106") == 2
    assert num_decodings("27") == 1  # 27 is too big for one letter
    print("All tests passed.")
