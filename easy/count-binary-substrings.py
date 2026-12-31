# Idea: a valid substring sits across the border of two neighbouring runs
# (like 000|11). Two runs of lengths a and b give min(a, b) such substrings.
# Time: O(n), Space: O(1)


def count_binary_substrings(s: str) -> int:
    total, prev, cur = 0, 0, 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            cur += 1
        else:
            total += min(prev, cur)
            prev, cur = cur, 1
    return total + min(prev, cur)


def brute_force(s):
    count = 0
    for i in range(len(s)):
        for j in range(i + 2, len(s) + 1, 2):
            t = s[i:j]
            half = len(t) // 2
            if len(set(t[:half])) == 1 and len(set(t[half:])) == 1 and t[0] != t[-1]:
                count += 1
    return count


if __name__ == "__main__":
    from itertools import product

    assert count_binary_substrings("00110011") == 6
    assert count_binary_substrings("10101") == 4
    assert count_binary_substrings("0") == 0
    for n in range(1, 11):
        for bits in product("01", repeat=n):
            s = "".join(bits)
            assert count_binary_substrings(s) == brute_force(s), s
    print("All tests passed.")
