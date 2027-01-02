# Idea: always smash the two heaviest stones, so keep them in a max-heap
# (Python's heap is a min-heap, so store negated weights).
# Time: O(n log n), Space: O(n)

import heapq


def last_stone_weight(stones: list[int]) -> int:
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        a, b = -heapq.heappop(heap), -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0


def simulate(stones):
    stones = sorted(stones)
    while len(stones) > 1:
        a, b = stones.pop(), stones.pop()
        if a != b:
            stones.append(a - b)
            stones.sort()
    return stones[0] if stones else 0


if __name__ == "__main__":
    import random

    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert last_stone_weight([1]) == 1
    assert last_stone_weight([3, 3]) == 0
    rng = random.Random(1046)
    for _ in range(300):
        stones = [rng.randint(1, 20) for _ in range(rng.randint(1, 10))]
        assert last_stone_weight(stones) == simulate(stones), stones
    print("All tests passed.")
