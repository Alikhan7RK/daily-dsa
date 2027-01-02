# Idea: a common divisor exists only if s1 + s2 == s2 + s1. Then the largest one
# is the prefix whose length is gcd(len(s1), len(s2)).
# Time: O(n + m), Space: O(n + m)

from math import gcd


def gcd_of_strings(str1: str, str2: str) -> str:
    if str1 + str2 != str2 + str1:
        return ""
    return str1[:gcd(len(str1), len(str2))]


def brute_force(a, b):
    for size in range(min(len(a), len(b)), 0, -1):
        t = a[:size]
        if len(a) % size == 0 and len(b) % size == 0:
            if t * (len(a) // size) == a and t * (len(b) // size) == b:
                return t
    return ""


if __name__ == "__main__":
    from itertools import product

    assert gcd_of_strings("ABCABC", "ABC") == "ABC"
    assert gcd_of_strings("ABABAB", "ABAB") == "AB"
    assert gcd_of_strings("LEET", "CODE") == ""
    for n in range(1, 7):
        for m in range(1, 5):
            for a in map("".join, product("AB", repeat=n)):
                b = (a * 3)[:m]
                assert gcd_of_strings(a, b) == brute_force(a, b), (a, b)
    print("All tests passed.")
