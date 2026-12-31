# Idea: copying a block of size d and pasting it to k blocks costs k steps, so
# the cheapest plan uses n's prime factors; the answer is their sum.
# Time: O(sqrt n), Space: O(1)


def min_steps(n: int) -> int:
    steps, d = 0, 2
    while d * d <= n:
        while n % d == 0:
            steps += d
            n //= d
        d += 1
    return steps + (n if n > 1 else 0)


def dp(n):
    best = [0, 0] + [float("inf")] * (n - 1)
    for i in range(2, n + 1):
        best[i] = min(best[d] + i // d for d in range(1, i) if i % d == 0)
    return best[n]


if __name__ == "__main__":
    assert min_steps(1) == 0
    assert min_steps(3) == 3  # copy, paste, paste
    assert min_steps(6) == 5
    for n in range(1, 400):
        assert min_steps(n) == dp(n), n
    print("All tests passed.")
