"""LeetCode #322 — Coin Change (Medium)

Return the fewest coins needed to make amount, with an unlimited supply of each
coin, or -1 if it cannot be made.

Idea (bottom-up DP over amounts):
    Let fewest[a] be the fewest coins that make amount a, with fewest[0] = 0.
    If the last coin used is c, the rest is the already solved amount a - c,
    so fewest[a] is the minimum of fewest[a - c] + 1 over all coins. Always
    taking the largest coin first would be wrong: for coins 1, 3, 4 and amount
    6 it gives 4 + 1 + 1 instead of 3 + 3.

Complexity:
    Time  O(amount * k) — k = number of coins.
    Space O(amount) — the DP table.
"""

from math import inf


def coin_change(coins: list[int], amount: int) -> int:
    fewest = [0] + [inf] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                fewest[a] = min(fewest[a], fewest[a - coin] + 1)
    return -1 if fewest[amount] == inf else fewest[amount]


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3  # 5 + 5 + 1
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2  # greedy would use three coins
    assert coin_change([186, 419, 83, 408], 6249) == 20
    print("All tests passed.")
