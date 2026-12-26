"""LeetCode #518 — Coin Change II (Medium)

Return the number of combinations of coins (unlimited supply of each) that
add up to amount. Order does not matter: 1+2 and 2+1 are the same.

Idea (unbounded knapsack, coins in the outer loop):
    ways[a] counts the combinations that make amount a, with ways[0] = 1.
    Process one coin at a time and, for every amount from that coin upward,
    add ways[a - coin]. Because each coin is fully handled before the next,
    every combination is counted in one fixed coin order, never as several
    orderings. (Swapping the two loops would count orderings instead.) Going
    upward lets the same coin be used again.

Complexity:
    Time  O(len(coins) * amount).
    Space O(amount).
"""

from functools import lru_cache


def change(amount: int, coins: list[int]) -> int:
    ways = [1] + [0] * amount
    for coin in coins:
        for a in range(coin, amount + 1):
            ways[a] += ways[a - coin]
    return ways[amount]


def brute_force(amount, coins):
    @lru_cache(maxsize=None)
    def count(i, remaining):
        if remaining == 0:
            return 1
        if i == len(coins):
            return 0
        return sum(count(i + 1, remaining - k * coins[i])
                   for k in range(remaining // coins[i] + 1))

    return count(0, amount)


if __name__ == "__main__":
    assert change(5, [1, 2, 5]) == 4
    assert change(3, [2]) == 0
    assert change(10, [10]) == 1
    assert change(0, [7]) == 1  # one way to make 0: use nothing
    for amount in range(0, 30):
        for coins in ([1, 2, 5], [2, 3], [3, 7, 11], [4]):
            assert change(amount, coins) == brute_force(amount, tuple(coins)), (amount, coins)
    print("All tests passed.")
