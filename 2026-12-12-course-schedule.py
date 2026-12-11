"""LeetCode #207 — Course Schedule (Medium)

There are num_courses courses, and a pair [a, b] means b must be taken before
a. Return True if all courses can be finished.

Idea (Kahn's topological sort):
    Finishing is possible exactly when the prerequisites contain no cycle.
    Start with the courses that have no open prerequisites. Taking a course
    lowers the count of the courses that depend on it, and any that reach zero
    can be taken next. Courses on a cycle never reach zero, so check whether
    every course was taken.

Complexity:
    Time  O(V + E) — each course and each prerequisite is handled once.
    Space O(V + E) — the adjacency list, the counts and the queue.
"""

from collections import deque


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    unlocks = [[] for _ in range(num_courses)]
    open_prereqs = [0] * num_courses
    for course, prereq in prerequisites:
        unlocks[prereq].append(course)
        open_prereqs[course] += 1

    queue = deque(c for c in range(num_courses) if open_prereqs[c] == 0)
    taken = 0
    while queue:
        course = queue.popleft()
        taken += 1
        for nxt in unlocks[course]:
            open_prereqs[nxt] -= 1
            if open_prereqs[nxt] == 0:
                queue.append(nxt)
    return taken == num_courses


if __name__ == "__main__":
    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    assert can_finish(3, []) is True
    # Diamond: 3 needs both 1 and 2, which both need 0. No cycle.
    assert can_finish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) is True
    # Course 0 is free, but 1 -> 2 -> 3 -> 1 is a cycle.
    assert can_finish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) is False
    print("All tests passed.")
