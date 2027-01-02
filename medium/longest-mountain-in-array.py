# Idea: keep the length of the current climb and descent. A mountain needs both
# to be positive; a flat step, or a new climb after a descent, starts over.
# Time: O(n), Space: O(1)


def longest_mountain(arr: list[int]) -> int:
    best = up = down = 0
    for a, b in zip(arr, arr[1:]):
        if (down and b > a) or b == a:
            up = down = 0
        if b > a:
            up += 1
        elif b < a:
            down += 1
        if up and down:
            best = max(best, up + down + 1)
    return best


def brute_force(arr):
    best = 0
    for i in range(len(arr)):
        for j in range(i + 2, len(arr)):
            part = arr[i:j + 1]
            top = part.index(max(part))
            if (0 < top < len(part) - 1
                    and all(x < y for x, y in zip(part[:top], part[1:top + 1]))
                    and all(x > y for x, y in zip(part[top:], part[top + 1:]))):
                best = max(best, len(part))
    return best


if __name__ == "__main__":
    import random

    assert longest_mountain([2, 1, 4, 7, 3, 2, 5]) == 5
    assert longest_mountain([2, 2, 2]) == 0
    assert longest_mountain([0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 0]) == 11
    rng = random.Random(845)
    for _ in range(500):
        arr = [rng.randint(0, 4) for _ in range(rng.randint(1, 10))]
        assert longest_mountain(arr) == brute_force(arr), arr
    print("All tests passed.")
