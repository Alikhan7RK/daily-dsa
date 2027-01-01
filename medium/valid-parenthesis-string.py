# Idea: track the fewest and most open "(" possible ("*" can be either or nothing);
# fail if the most drops below 0, and the fewest must reach 0 at the end.
# Time: O(n), Space: O(1)


def check_valid_string(s: str) -> bool:
    low = high = 0
    for ch in s:
        if ch == "(":
            low, high = low + 1, high + 1
        elif ch == ")":
            low, high = low - 1, high - 1
        else:
            low, high = low - 1, high + 1
        if high < 0:
            return False
        low = max(low, 0)
    return low == 0


def brute_force(s):
    from itertools import product

    stars = [i for i, ch in enumerate(s) if ch == "*"]
    for choice in product(["(", ")", ""], repeat=len(stars)):
        t = list(s)
        for i, c in zip(stars, choice):
            t[i] = c
        depth = 0
        for ch in "".join(t):
            depth += 1 if ch == "(" else -1
            if depth < 0:
                break
        else:
            if depth == 0:
                return True
    return False


if __name__ == "__main__":
    import random

    assert check_valid_string("()") is True
    assert check_valid_string("(*)") is True
    assert check_valid_string("(*))") is True
    assert check_valid_string("((*") is False
    rng = random.Random(678)
    for _ in range(500):
        s = "".join(rng.choice("()*") for _ in range(rng.randint(0, 8)))
        assert check_valid_string(s) == brute_force(s), s
    print("All tests passed.")
