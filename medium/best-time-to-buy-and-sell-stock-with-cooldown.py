# Idea: track the best profit while holding, just sold (cooldown next) and
# resting; each day's states come from yesterday's, so three variables do.
# Time: O(n), Space: O(1)


def max_profit(prices: list[int]) -> int:
    hold, sold, rest = float("-inf"), 0, 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)


def brute_force(prices):
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def best(i, holding):
        if i >= len(prices):
            return 0
        skip = best(i + 1, holding)
        if holding:
            return max(skip, prices[i] + best(i + 2, False))  # sell, then cool down
        return max(skip, -prices[i] + best(i + 1, True))

    return best(0, False)


if __name__ == "__main__":
    import random

    assert max_profit([1, 2, 3, 0, 2]) == 3  # buy, sell, cooldown, buy, sell
    assert max_profit([1]) == 0
    assert max_profit([5, 4, 3]) == 0
    rng = random.Random(309)
    for _ in range(300):
        prices = [rng.randint(0, 9) for _ in range(rng.randint(1, 10))]
        assert max_profit(prices) == brute_force(prices), prices
    print("All tests passed.")
