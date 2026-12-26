"""LeetCode #509 — Fibonacci Number (Easy)

Return F(n), where F(0) = 0, F(1) = 1 and F(n) = F(n - 1) + F(n - 2).

Idea (keep the last two values):
    Plain recursion recomputes the same values again and again (exponential
    time). Build upward instead: each value needs only the two before it, so
    keep those two and slide them forward n times.

Complexity:
    Time  O(n).
    Space O(1).
"""


def fib(n: int) -> int:
    a, b = 0, 1  # F(i), F(i + 1)
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(3) == 2
    assert fib(4) == 3
    assert fib(30) == 832040
    assert [fib(i) for i in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    print("All tests passed.")
