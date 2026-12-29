# Idea: walk the list keeping a set of values seen; x pairs with an earlier
# value that is 2x or x / 2. Checking both directions covers either order.
# Time: O(n), Space: O(n)


def check_if_exist(arr: list[int]) -> bool:
    seen = set()
    for x in arr:
        if 2 * x in seen or (x % 2 == 0 and x // 2 in seen):
            return True
        seen.add(x)
    return False


if __name__ == "__main__":
    assert check_if_exist([10, 2, 5, 3]) is True  # 10 = 2 * 5
    assert check_if_exist([3, 1, 7, 11]) is False
    assert check_if_exist([0, 0]) is True  # two different zeros
    assert check_if_exist([0]) is False  # one zero is not a pair
    assert check_if_exist([-2, 0, 10, -19, 4, 6, -8]) is False
    assert check_if_exist([7, 1, 14, 11]) is True
    print("All tests passed.")
