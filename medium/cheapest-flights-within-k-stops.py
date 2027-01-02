# Idea: after round r, cost[v] is the cheapest price using at most r flights.
# Run k + 1 rounds, each relaxing edges from the previous round's costs only.
# Time: O(k * E), Space: O(n)


def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    cost = [float("inf")] * n
    cost[src] = 0
    for _ in range(k + 1):
        nxt = cost[:]
        for u, v, price in flights:
            nxt[v] = min(nxt[v], cost[u] + price)
        cost = nxt
    return cost[dst] if cost[dst] < float("inf") else -1


def brute_force(n, flights, src, dst, k):
    best = float("inf")
    stack = [(src, 0, 0)]
    while stack:
        node, spent, used = stack.pop()
        if node == dst:
            best = min(best, spent)
        if used == k + 1:
            continue
        for u, v, price in flights:
            if u == node:
                stack.append((v, spent + price, used + 1))
    return best if best < float("inf") else -1


if __name__ == "__main__":
    import random

    flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    assert find_cheapest_price(4, flights, 0, 3, 1) == 700
    assert find_cheapest_price(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1) == 200
    assert find_cheapest_price(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0) == 500
    rng = random.Random(787)
    for _ in range(200):
        n = rng.randint(2, 5)
        flights = [[rng.randrange(n), rng.randrange(n), rng.randint(1, 9)] for _ in range(6)]
        flights = [f for f in flights if f[0] != f[1]]
        src, dst, k = rng.randrange(n), rng.randrange(n), rng.randint(0, 3)
        assert find_cheapest_price(n, flights, src, dst, k) == brute_force(n, flights, src, dst, k)
    print("All tests passed.")
