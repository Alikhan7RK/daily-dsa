"""LeetCode #739 — Daily Temperatures (Medium)

For each day, return how many days you'd wait for a warmer temperature, or 0
if none comes.

Idea (monotonic stack):
    Keep a stack of indices of days still waiting for a warmer day; their
    temperatures decrease from bottom to top. When today is warmer than the
    day on top, that day's wait is over: pop it and record the gap. Then push
    today.

Complexity:
    Time  O(n) — each index is pushed and popped at most once.
    Space O(n) — the stack.
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    answer = [0] * len(temperatures)
    stack = []  # indices waiting for a warmer day
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    assert daily_temperatures([50]) == [0]
    assert daily_temperatures([70, 70, 70]) == [0, 0, 0]
    print("All tests passed.")
