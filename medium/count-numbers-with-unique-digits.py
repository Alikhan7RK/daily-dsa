# Idea: a k-digit number with distinct digits has 9 choices for the first digit,
# then 9, 8, 7, ... for the rest. Add these counts for k = 1..n, plus 1 for 0.
# Time: O(n), Space: O(1)


def count_numbers_with_unique_digits(n: int) -> int:
    total, count = 1, 9
    for k in range(1, min(n, 10) + 1):
        total += count
        count *= 10 - k
    return total


if __name__ == "__main__":
    assert count_numbers_with_unique_digits(0) == 1
    assert count_numbers_with_unique_digits(2) == 91
    assert count_numbers_with_unique_digits(3) == 739
    for n in range(5):
        expected = sum(len(set(str(x))) == len(str(x)) for x in range(10**n))
        assert count_numbers_with_unique_digits(n) == expected, n
    assert count_numbers_with_unique_digits(11) == count_numbers_with_unique_digits(10)
    print("All tests passed.")
