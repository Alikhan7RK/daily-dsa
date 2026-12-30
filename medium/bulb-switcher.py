# Idea: bulb i is toggled once per divisor of i, and only perfect squares have
# an odd number of divisors, so the bulbs left on are the squares up to n.
# Time: O(1) (integer square root), Space: O(1)

from math import isqrt


def bulb_switch(n: int) -> int:
    return isqrt(n)


def simulate(n):
    bulbs = [False] * (n + 1)
    for step in range(1, n + 1):
        for i in range(step, n + 1, step):
            bulbs[i] = not bulbs[i]
    return sum(bulbs)


if __name__ == "__main__":
    assert bulb_switch(3) == 1
    assert bulb_switch(0) == 0
    assert bulb_switch(1) == 1
    for n in range(200):
        assert bulb_switch(n) == simulate(n), n
    print("All tests passed.")
