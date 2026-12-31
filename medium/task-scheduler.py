# Idea: the most frequent task (count m) forces (m - 1) * (n + 1) slots plus one
# per task tied at m; with more tasks than that, no idle time is needed.
# Time: O(t), Space: O(1) (26 task types)

from collections import Counter


def least_interval(tasks: list[str], n: int) -> int:
    counts = Counter(tasks).values()
    m = max(counts)
    tied = sum(c == m for c in counts)
    return max(len(tasks), (m - 1) * (n + 1) + tied)


def simulate(tasks, n):
    remaining = Counter(tasks)
    ready_at = {t: 0 for t in remaining}
    time = 0
    while remaining:
        ready = [t for t in remaining if ready_at[t] <= time]
        if ready:
            t = max(ready, key=lambda x: (remaining[x], x))
            remaining[t] -= 1
            if not remaining[t]:
                del remaining[t]
            ready_at[t] = time + n + 1
        time += 1
    return time


if __name__ == "__main__":
    import random

    assert least_interval(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert least_interval(["A", "C", "A", "B", "D", "B"], 1) == 6
    assert least_interval(["A", "A", "A", "B", "B", "B"], 3) == 10
    assert least_interval(["A"], 5) == 1
    rng = random.Random(621)
    for _ in range(300):
        tasks = [rng.choice("ABCD") for _ in range(rng.randint(1, 12))]
        n = rng.randint(0, 4)
        assert least_interval(tasks, n) == simulate(tasks, n), (tasks, n)
    print("All tests passed.")
