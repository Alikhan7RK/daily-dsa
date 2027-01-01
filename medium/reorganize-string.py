# Idea: impossible if a letter fills more than half; else write letters, most
# frequent first, into even slots and then odd ones, so no equal neighbours.
# Time: O(n) (plus sorting at most 26 letters), Space: O(n)

from collections import Counter


def reorganize_string(s: str) -> str:
    counts = Counter(s)
    if max(counts.values()) > (len(s) + 1) // 2:
        return ""
    slots = list(range(0, len(s), 2)) + list(range(1, len(s), 2))
    out = [""] * len(s)
    k = 0
    for ch, c in counts.most_common():
        for _ in range(c):
            out[slots[k]] = ch
            k += 1
    return "".join(out)


if __name__ == "__main__":
    import random

    assert reorganize_string("aab") == "aba"
    assert reorganize_string("aaab") == ""
    rng = random.Random(767)
    for _ in range(500):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        out = reorganize_string(s)
        possible = max(Counter(s).values()) <= (len(s) + 1) // 2
        if possible:
            assert sorted(out) == sorted(s) and all(a != b for a, b in zip(out, out[1:])), s
        else:
            assert out == "", s
    print("All tests passed.")
