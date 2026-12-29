# Idea: while k allows, drop earlier digits larger than the current one (an
# increasing stack); drop leftovers from the end, then strip leading zeros.
# Time: O(n), Space: O(n)


def remove_kdigits(num: str, k: int) -> str:
    stack = []
    for d in num:
        while k and stack and stack[-1] > d:
            stack.pop()
            k -= 1
        stack.append(d)
    if k:
        stack = stack[:-k]
    return "".join(stack).lstrip("0") or "0"


if __name__ == "__main__":
    import random
    from itertools import combinations

    assert remove_kdigits("1432219", 3) == "1219"
    assert remove_kdigits("10200", 1) == "200"  # leading zero removed
    assert remove_kdigits("10", 2) == "0"
    assert remove_kdigits("112", 1) == "11"
    rng = random.Random(402)
    for _ in range(300):
        num = "".join(rng.choice("0123456789") for _ in range(rng.randint(1, 7)))
        k = rng.randint(0, len(num))
        keep = len(num) - k
        best = min((int("".join(c)) if c else 0) for c in combinations(num, keep))
        assert remove_kdigits(num, k) == str(best), (num, k)
    print("All tests passed.")
