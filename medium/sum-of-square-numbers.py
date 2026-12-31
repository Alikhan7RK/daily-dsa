# Idea: look for a^2 + b^2 = c with a from 0 up and b from sqrt(c) down: if
# the sum is too small, raise a; if too big, lower b.
# Time: O(sqrt c), Space: O(1)

from math import isqrt


def judge_square_sum(c: int) -> bool:
    a, b = 0, isqrt(c)
    while a <= b:
        total = a * a + b * b
        if total == c:
            return True
        if total < c:
            a += 1
        else:
            b -= 1
    return False


if __name__ == "__main__":
    assert judge_square_sum(5) is True  # 1 + 4
    assert judge_square_sum(3) is False
    assert judge_square_sum(0) is True
    assert judge_square_sum(2) is True  # 1 + 1
    sums = {a * a + b * b for a in range(80) for b in range(80)}
    for c in range(5000):
        assert judge_square_sum(c) == (c in sums), c
    print("All tests passed.")
