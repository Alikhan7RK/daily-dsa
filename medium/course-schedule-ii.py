# Idea: take courses with no unmet prerequisites first; taking one lowers the
# count of each course that needs it. If some are never freed, there's a cycle.
# Time: O(V + E), Space: O(V + E)

from collections import deque


def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    needs = [0] * num_courses
    unlocks = [[] for _ in range(num_courses)]
    for course, pre in prerequisites:
        needs[course] += 1
        unlocks[pre].append(course)
    queue = deque(c for c in range(num_courses) if needs[c] == 0)
    order = []
    while queue:
        c = queue.popleft()
        order.append(c)
        for nxt in unlocks[c]:
            needs[nxt] -= 1
            if needs[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == num_courses else []


def valid(n, prereqs, order):
    pos = {c: i for i, c in enumerate(order)}
    return sorted(order) == list(range(n)) and all(pos[p] < pos[c] for c, p in prereqs)


if __name__ == "__main__":
    assert find_order(2, [[1, 0]]) == [0, 1]
    prereqs = [[1, 0], [2, 0], [3, 1], [3, 2]]
    assert valid(4, prereqs, find_order(4, prereqs))
    assert find_order(1, []) == [0]
    assert find_order(2, [[0, 1], [1, 0]]) == []  # cycle
    assert find_order(3, [[0, 1], [1, 2], [2, 0]]) == []
    print("All tests passed.")
