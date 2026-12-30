# Idea: a ^ b adds without carries and (a & b) << 1 is the carry; repeat until
# no carry is left. Python ints are unbounded, so mask to 32 bits as C would.
# Time: O(1) (at most 32 rounds), Space: O(1)

MASK = 0xFFFFFFFF


def get_sum(a: int, b: int) -> int:
    a, b = a & MASK, b & MASK
    while b:
        a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
    return a if a < 1 << 31 else ~(a ^ MASK)  # back to a signed value


if __name__ == "__main__":
    import random

    assert get_sum(1, 2) == 3
    assert get_sum(2, 3) == 5
    assert get_sum(-1, 1) == 0
    assert get_sum(-5, -7) == -12
    rng = random.Random(371)
    for _ in range(1000):
        a, b = rng.randint(-1000, 1000), rng.randint(-1000, 1000)
        assert get_sum(a, b) == a + b, (a, b)
    print("All tests passed.")
