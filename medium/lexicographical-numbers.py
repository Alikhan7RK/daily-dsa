# Idea: walk the numbers as a tree in preorder: go to x * 10 when it fits;
# otherwise step to x + 1, first climbing up while x ends in 9 or passes n.
# Time: O(n), Space: O(1) apart from the result


def lexical_order(n: int) -> list[int]:
    result = []
    x = 1
    for _ in range(n):
        result.append(x)
        if x * 10 <= n:
            x *= 10
        else:
            while x % 10 == 9 or x + 1 > n:
                x //= 10
            x += 1
    return result


if __name__ == "__main__":
    assert lexical_order(13) == [1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9]
    assert lexical_order(2) == [1, 2]
    assert lexical_order(1) == [1]
    for n in range(1, 1200):
        assert lexical_order(n) == sorted(range(1, n + 1), key=str), n
    print("All tests passed.")
