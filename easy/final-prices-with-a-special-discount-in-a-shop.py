# Idea: each item's discount is the first later price that is <= it. Keep a
# stack of indices still waiting; a new price settles every waiting price >= it.
# Time: O(n), Space: O(n)


def final_prices(prices: list[int]) -> list[int]:
    result = prices[:]
    stack = []  # indices with no discount yet, prices increasing
    for i, p in enumerate(prices):
        while stack and prices[stack[-1]] >= p:
            result[stack.pop()] -= p
        stack.append(i)
    return result


def brute_force(prices):
    out = []
    for i, p in enumerate(prices):
        discount = next((q for q in prices[i + 1:] if q <= p), 0)
        out.append(p - discount)
    return out


if __name__ == "__main__":
    import random

    assert final_prices([8, 4, 6, 2, 3]) == [4, 2, 4, 2, 3]
    assert final_prices([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert final_prices([10, 1, 1, 6]) == [9, 0, 1, 6]
    rng = random.Random(1475)
    for _ in range(300):
        prices = [rng.randint(1, 9) for _ in range(rng.randint(1, 10))]
        assert final_prices(prices) == brute_force(prices), prices
    print("All tests passed.")
