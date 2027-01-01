# Idea: track the best profit while holding a share and while not holding one.
# Selling moves from hold to free and pays the fee; buying goes the other way.
# Time: O(n), Space: O(1)


def max_profit(prices: list[int], fee: int) -> int:
    hold, free = float("-inf"), 0
    for p in prices:
        hold, free = max(hold, free - p), max(free, hold + p - fee)
    return free


def brute_force(prices, fee):
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def best(i, holding):
        if i == len(prices):
            return 0
        skip = best(i + 1, holding)
        if holding:
            return max(skip, prices[i] - fee + best(i + 1, False))
        return max(skip, -prices[i] + best(i + 1, True))

    return best(0, False)


if __name__ == "__main__":
    import random

    assert max_profit([1, 3, 2, 8, 4, 9], 2) == 8
    assert max_profit([1, 3, 7, 5, 10, 3], 3) == 6
    assert max_profit([5], 1) == 0
    rng = random.Random(714)
    for _ in range(300):
        prices = [rng.randint(1, 9) for _ in range(rng.randint(1, 10))]
        fee = rng.randint(0, 3)
        assert max_profit(prices, fee) == brute_force(prices, fee), (prices, fee)
    print("All tests passed.")
