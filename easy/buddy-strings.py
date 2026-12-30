# Idea: one swap fixes s exactly when they differ in two positions holding
# crossed letters. If s == goal, swapping a repeated letter keeps it the same.
# Time: O(n), Space: O(1) (26 letters at most in the set)


def buddy_strings(s: str, goal: str) -> bool:
    if len(s) != len(goal):
        return False
    if s == goal:
        return len(set(s)) < len(s)
    diff = [i for i in range(len(s)) if s[i] != goal[i]]
    return len(diff) == 2 and s[diff[0]] == goal[diff[1]] and s[diff[1]] == goal[diff[0]]


def brute_force(s, goal):
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            t = list(s)
            t[i], t[j] = t[j], t[i]
            if "".join(t) == goal:
                return True
    return False


if __name__ == "__main__":
    import random

    assert buddy_strings("ab", "ba") is True
    assert buddy_strings("ab", "ab") is False  # must swap, and that changes it
    assert buddy_strings("aa", "aa") is True
    assert buddy_strings("abc", "ab") is False
    rng = random.Random(859)
    for _ in range(500):
        n = rng.randint(1, 5)
        s = "".join(rng.choice("abc") for _ in range(n))
        goal = "".join(rng.choice("abc") for _ in range(n))
        assert buddy_strings(s, goal) == brute_force(s, goal), (s, goal)
    print("All tests passed.")
