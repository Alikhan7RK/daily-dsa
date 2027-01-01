# Idea: for "I" place the smallest number still free (anything after is larger);
# for "D" place the largest. The last slot gets the one number left.
# Time: O(n), Space: O(1) apart from the result


def di_string_match(s: str) -> list[int]:
    lo, hi = 0, len(s)
    perm = []
    for ch in s:
        if ch == "I":
            perm.append(lo)
            lo += 1
        else:
            perm.append(hi)
            hi -= 1
    return perm + [lo]


if __name__ == "__main__":
    from itertools import product

    assert di_string_match("IDID") == [0, 4, 1, 3, 2]
    assert di_string_match("III") == [0, 1, 2, 3]
    assert di_string_match("DDI") == [3, 2, 0, 1]
    for n in range(1, 8):
        for s in map("".join, product("ID", repeat=n)):
            p = di_string_match(s)
            assert sorted(p) == list(range(n + 1))
            assert all((p[i] < p[i + 1]) == (c == "I") for i, c in enumerate(s)), s
    print("All tests passed.")
