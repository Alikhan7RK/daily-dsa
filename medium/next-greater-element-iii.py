# Idea: take the next permutation of n's digits (pivot, swap with the next
# larger digit, reverse the tail); -1 if there is none or it passes 32 bits.
# Time: O(d) for d digits, Space: O(d)


def next_greater_element(n: int) -> int:
    d = list(str(n))
    i = len(d) - 2
    while i >= 0 and d[i] >= d[i + 1]:
        i -= 1
    if i < 0:
        return -1
    j = len(d) - 1
    while d[j] <= d[i]:
        j -= 1
    d[i], d[j] = d[j], d[i]
    d[i + 1:] = reversed(d[i + 1:])
    result = int("".join(d))
    return result if result < 2**31 else -1


if __name__ == "__main__":
    from itertools import permutations

    assert next_greater_element(12) == 21
    assert next_greater_element(21) == -1
    assert next_greater_element(230241) == 230412
    assert next_greater_element(2147483486) == -1  # over 32 bits
    for n in range(1, 5000):
        bigger = [int("".join(p)) for p in permutations(str(n)) if int("".join(p)) > n]
        assert next_greater_element(n) == (min(bigger) if bigger else -1), n
    print("All tests passed.")
