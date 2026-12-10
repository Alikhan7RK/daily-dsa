"""LeetCode #121 — Best Time to Buy and Sell Stock (Easy)

Given daily prices, pick one day to buy and a later day to sell to maximize
profit. Return the max profit, or 0 if no profit is possible.

Idea (one pass, running minimum):
    Walk the prices once while tracking the cheapest price seen so far. On each
    day, selling today would earn price - cheapest; keep the best such value.
    The buy day is always before the sell day because the minimum only covers
    days already passed.

Complexity:
    Time  O(n) — one pass over the prices.
    Space O(1) — two variables.
"""


def max_profit(prices: list[int]) -> int:
    cheapest = float("inf")
    best = 0
    for p in prices:
        cheapest = min(cheapest, p)
        best = max(best, p - cheapest)
    return best


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([5]) == 0
    assert max_profit([]) == 0
    assert max_profit([2, 4, 1, 7]) == 6
    print("All tests passed.")
