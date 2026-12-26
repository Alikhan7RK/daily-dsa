"""LeetCode #326 — Power of Three (Easy)

Return True if n is 3 to some non-negative integer power.

Idea (divisor of the largest power of 3):
    3 is prime, so the divisors of 3^19 are exactly 3^0 .. 3^19. 3^19 =
    1162261467 is the largest power of 3 that fits in a signed 32-bit int,
    which is the input range. So a positive n is a power of 3 exactly when it
    divides 3^19. No loop needed.

Complexity:
    Time  O(1).
    Space O(1).
"""

MAX_POWER_OF_THREE = 3**19  # 1162261467, the largest that fits in 32 bits


def is_power_of_three(n: int) -> bool:
    return n > 0 and MAX_POWER_OF_THREE % n == 0


if __name__ == "__main__":
    assert is_power_of_three(27) is True
    assert is_power_of_three(0) is False
    assert is_power_of_three(-1) is False
    assert is_power_of_three(1) is True  # 3^0
    assert is_power_of_three(45) is False  # 3^2 * 5
    assert is_power_of_three(MAX_POWER_OF_THREE) is True
    powers = {3**k for k in range(20)}
    for n in range(-5, 60000):
        assert is_power_of_three(n) == (n in powers), n
    print("All tests passed.")
