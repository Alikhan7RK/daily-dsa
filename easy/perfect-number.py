# Idea: divisors come in pairs d and n // d, so checking d up to sqrt(n) finds
# all of them. n is perfect when its proper divisors add up to n.
# Time: O(sqrt n), Space: O(1)


def check_perfect_number(num: int) -> bool:
    if num < 2:
        return False
    total, d = 1, 2
    while d * d <= num:
        if num % d == 0:
            total += d
            if d != num // d:
                total += num // d
        d += 1
    return total == num


if __name__ == "__main__":
    assert check_perfect_number(28) is True
    assert check_perfect_number(7) is False
    assert check_perfect_number(1) is False
    assert check_perfect_number(33550336) is True
    perfect = [n for n in range(1, 10000) if sum(d for d in range(1, n) if n % d == 0) == n]
    assert perfect == [6, 28, 496, 8128]
    for n in range(1, 10000):
        assert check_perfect_number(n) == (n in perfect), n
    print("All tests passed.")
