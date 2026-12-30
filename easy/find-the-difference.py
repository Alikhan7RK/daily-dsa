# Idea: t is s shuffled plus one letter. XOR every character code of both
# strings: matching letters cancel out, leaving only the added one.
# Time: O(n), Space: O(1)


def find_the_difference(s: str, t: str) -> str:
    code = 0
    for ch in s + t:
        code ^= ord(ch)
    return chr(code)


if __name__ == "__main__":
    import random

    assert find_the_difference("abcd", "abcde") == "e"
    assert find_the_difference("", "y") == "y"
    assert find_the_difference("aa", "aaa") == "a"  # added letter already present
    rng = random.Random(389)
    for _ in range(300):
        s = "".join(rng.choice("abcz") for _ in range(rng.randint(0, 10)))
        extra = rng.choice("abcz")
        t = list(s + extra)
        rng.shuffle(t)
        assert find_the_difference(s, "".join(t)) == extra, (s, t)
    print("All tests passed.")
