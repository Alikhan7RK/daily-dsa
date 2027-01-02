# Idea: appending a bit turns value v into 2v + bit. Only v mod 5 matters for
# divisibility, so keep the remainder and the numbers never grow.
# Time: O(n), Space: O(1) apart from the result


def prefixes_div_by5(nums: list[int]) -> list[bool]:
    result, r = [], 0
    for bit in nums:
        r = (2 * r + bit) % 5
        result.append(r == 0)
    return result


if __name__ == "__main__":
    import random

    assert prefixes_div_by5([0, 1, 1]) == [True, False, False]
    assert prefixes_div_by5([1, 1, 1]) == [False, False, False]
    assert prefixes_div_by5([1, 0, 1]) == [False, False, True]  # 101 = 5
    rng = random.Random(1018)
    bits = [rng.randint(0, 1) for _ in range(60)]
    expected = [int("".join(map(str, bits[:i + 1])), 2) % 5 == 0 for i in range(60)]
    assert prefixes_div_by5(bits) == expected
    print("All tests passed.")
