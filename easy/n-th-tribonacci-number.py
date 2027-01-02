# Idea: each term is the sum of the three before it, so slide a window of the
# last three values forward n times.
# Time: O(n), Space: O(1)


def tribonacci(n: int) -> int:
    a, b, c = 0, 1, 1
    for _ in range(n):
        a, b, c = b, c, a + b + c
    return a


if __name__ == "__main__":
    assert tribonacci(0) == 0
    assert tribonacci(1) == 1
    assert tribonacci(2) == 1
    assert tribonacci(4) == 4
    assert tribonacci(25) == 1389537
    assert [tribonacci(i) for i in range(10)] == [0, 1, 1, 2, 4, 7, 13, 24, 44, 81]
    print("All tests passed.")
