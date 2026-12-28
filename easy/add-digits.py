# Idea: a number and its digit sum leave the same remainder mod 9, so repeating
# the sum ends at num % 9, except that multiples of 9 end at 9 (and 0 at 0).
# Time: O(1), Space: O(1)


def add_digits(num: int) -> int:
    if num == 0:
        return 0
    return 1 + (num - 1) % 9


def slow(num):
    while num >= 10:
        num = sum(int(d) for d in str(num))
    return num


if __name__ == "__main__":
    assert add_digits(38) == 2  # 3 + 8 = 11, 1 + 1 = 2
    assert add_digits(0) == 0
    assert add_digits(9) == 9
    assert add_digits(18) == 9
    for n in range(20000):
        assert add_digits(n) == slow(n), n
    print("All tests passed.")
