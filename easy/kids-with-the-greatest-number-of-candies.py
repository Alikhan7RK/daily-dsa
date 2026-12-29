# Idea: a kid can end up with the most candies if their count plus all the
# extra candies reaches the current maximum (ties count).
# Time: O(n), Space: O(1) apart from the result


def kids_with_candies(candies: list[int], extra_candies: int) -> list[bool]:
    most = max(candies)
    return [c + extra_candies >= most for c in candies]


if __name__ == "__main__":
    assert kids_with_candies([2, 3, 5, 1, 3], 3) == [True, True, True, False, True]
    assert kids_with_candies([4, 2, 1, 1, 2], 1) == [True, False, False, False, False]
    assert kids_with_candies([12, 1, 12], 10) == [True, False, True]
    print("All tests passed.")
