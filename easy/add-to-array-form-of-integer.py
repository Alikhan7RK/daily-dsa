# Idea: add k to the last digit and treat the whole running value as the
# carry: keep its last digit, divide it by 10, and move one place left.
# Time: O(max(n, log k)), Space: O(1) apart from the result


def add_to_array_form(num: list[int], k: int) -> list[int]:
    result = []
    i, carry = len(num) - 1, k
    while i >= 0 or carry:
        if i >= 0:
            carry += num[i]
            i -= 1
        carry, digit = divmod(carry, 10)
        result.append(digit)
    return result[::-1]


if __name__ == "__main__":
    import random

    assert add_to_array_form([1, 2, 0, 0], 34) == [1, 2, 3, 4]
    assert add_to_array_form([2, 7, 4], 181) == [4, 5, 5]
    assert add_to_array_form([2, 1, 5], 806) == [1, 0, 2, 1]
    assert add_to_array_form([0], 0) == [0]
    rng = random.Random(989)
    for _ in range(300):
        a, k = rng.randint(0, 10**6), rng.randint(0, 10**8)
        assert add_to_array_form([int(d) for d in str(a)], k) == [int(d) for d in str(a + k)]
    print("All tests passed.")
