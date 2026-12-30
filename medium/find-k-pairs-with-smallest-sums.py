# Idea: think of a grid where row i pairs nums1[i] with nums2. Each row is
# sorted, so a min-heap holding each row's next pair yields the k smallest.
# Time: O(k log k), Space: O(k)

import heapq


def k_smallest_pairs(nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
    heap = [(nums1[i] + nums2[0], i, 0) for i in range(min(k, len(nums1)))]
    heapq.heapify(heap)
    result = []
    while heap and len(result) < k:
        _, i, j = heapq.heappop(heap)
        result.append([nums1[i], nums2[j]])
        if j + 1 < len(nums2):
            heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
    return result


if __name__ == "__main__":
    import random

    assert k_smallest_pairs([1, 7, 11], [2, 4, 6], 3) == [[1, 2], [1, 4], [1, 6]]
    assert sorted(k_smallest_pairs([1, 1, 2], [1, 2, 3], 2)) == [[1, 1], [1, 1]]
    assert len(k_smallest_pairs([1, 2], [3], 3)) == 2  # fewer pairs than k
    rng = random.Random(373)
    for _ in range(300):
        a = sorted(rng.randint(-5, 5) for _ in range(rng.randint(1, 5)))
        b = sorted(rng.randint(-5, 5) for _ in range(rng.randint(1, 5)))
        k = rng.randint(1, 30)
        got = k_smallest_pairs(a, b, k)
        all_sums = sorted(x + y for x in a for y in b)
        assert [x + y for x, y in got] == all_sums[:k], (a, b, k)
    print("All tests passed.")
