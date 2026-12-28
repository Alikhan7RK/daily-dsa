# Idea: with unlimited trades, any rise from one day to the next can be taken
# as its own trade, and a long rise is just the sum of its daily steps.
# Time: O(n), Space: O(1)


def max_profit(prices: list[int]) -> int:
    return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 7
    assert max_profit([1, 2, 3, 4, 5]) == 4
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([5]) == 0
    print("All tests passed.")
