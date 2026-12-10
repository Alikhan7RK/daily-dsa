"""LeetCode #155 — Min Stack (Medium)

Design a stack with push, pop, top and get_min, each in O(1) time.

Idea (store the running minimum with each element):
    Push pairs (value, minimum of the stack up to and including this value).
    The top pair then always knows the current minimum, and popping it
    restores the previous minimum automatically, with no searching.

Complexity:
    Time  O(1) for every operation.
    Space O(n) — one extra number stored per element.
"""


class MinStack:
    def __init__(self):
        self.stack = []  # (value, min so far)

    def push(self, val: int) -> None:
        current_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def get_min(self) -> int:
        return self.stack[-1][1]


if __name__ == "__main__":
    s = MinStack()
    s.push(-2); s.push(0); s.push(-3)
    assert s.get_min() == -3
    s.pop()
    assert s.top() == 0 and s.get_min() == -2

    s = MinStack()
    s.push(5); s.push(5); s.pop()          # duplicate minimums
    assert s.get_min() == 5

    s = MinStack()
    s.push(1)
    assert s.top() == 1 and s.get_min() == 1

    s = MinStack()
    for v in [3, 2, 1]:
        s.push(v)
    mins = []
    while s.stack:
        mins.append(s.get_min())
        s.pop()
    assert mins == [1, 2, 3]
    print("All tests passed.")
