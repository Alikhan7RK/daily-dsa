"""LeetCode #225 — Implement Stack using Queues (Easy)

Build a last-in-first-out stack using only queue operations: add to the back,
remove from the front, look at the front, size.

Idea (rotate the queue on push):
    Keep the queue ordered so its front is the top of the stack. When pushing
    x, add it to the back, then move every older element from the front to
    the back. Afterwards x is at the front. Pop and top are then plain queue
    operations.

Complexity:
    Time  O(n) for push, O(1) for pop, top and empty.
    Space O(n) — one queue.
"""

import random
from collections import deque


class MyStack:
    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return not self.q


if __name__ == "__main__":
    s = MyStack()
    s.push(1)
    s.push(2)
    assert s.top() == 2
    assert s.pop() == 2
    assert s.empty() is False
    assert s.pop() == 1
    assert s.empty() is True
    rng = random.Random(225)
    s, ref = MyStack(), []
    for _ in range(1000):
        if ref and rng.random() < 0.4:
            assert s.pop() == ref.pop()
        else:
            x = rng.randint(0, 99)
            s.push(x)
            ref.append(x)
        assert s.empty() == (not ref)
        if ref:
            assert s.top() == ref[-1]
    print("All tests passed.")
