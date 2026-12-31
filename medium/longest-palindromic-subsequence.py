# Idea: a palindromic subsequence reads the same backwards, so the longest one
# is the longest common subsequence of s and reversed s.
# Time: O(n^2), Space: O(n) for one DP row


def longest_palindrome_subseq(s: str) -> int:
    t = s[::-1]
    prev = [0] * (len(t) + 1)
    for a in s:
        cur = [0] * (len(t) + 1)
        for j, b in enumerate(t, 1):
            cur[j] = prev[j - 1] + 1 if a == b else max(prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


def brute_force(s):
    from itertools import combinations

    for size in range(len(s), 0, -1):
        for idx in combinations(range(len(s)), size):
            sub = "".join(s[i] for i in idx)
            if sub == sub[::-1]:
                return size
    return 0


if __name__ == "__main__":
    import random

    assert longest_palindrome_subseq("bbbab") == 4  # bbbb
    assert longest_palindrome_subseq("cbbd") == 2
    assert longest_palindrome_subseq("a") == 1
    rng = random.Random(516)
    for _ in range(200):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 9)))
        assert longest_palindrome_subseq(s) == brute_force(s), s
    print("All tests passed.")
