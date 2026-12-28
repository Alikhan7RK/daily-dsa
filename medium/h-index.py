# Idea: count papers by citations, capping at n (an h-index is at most n).
# Walking h down from n, the first h with at least h papers cited >= h wins.
# Time: O(n), Space: O(n)


def h_index(citations: list[int]) -> int:
    n = len(citations)
    buckets = [0] * (n + 1)
    for c in citations:
        buckets[min(c, n)] += 1
    papers = 0
    for h in range(n, -1, -1):
        papers += buckets[h]
        if papers >= h:
            return h
    return 0


if __name__ == "__main__":
    import random

    assert h_index([3, 0, 6, 1, 5]) == 3
    assert h_index([1, 3, 1]) == 1
    assert h_index([0, 0]) == 0
    assert h_index([100]) == 1
    rng = random.Random(274)
    for _ in range(300):
        cites = [rng.randint(0, 10) for _ in range(rng.randint(1, 10))]
        expected = max(h for h in range(len(cites) + 1) if sum(c >= h for c in cites) >= h)
        assert h_index(cites) == expected, cites
    print("All tests passed.")
