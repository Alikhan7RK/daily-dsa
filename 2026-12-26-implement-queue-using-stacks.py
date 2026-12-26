"""LeetCode #232 — Implement Queue using Stacks (Easy)

Build a first-in-first-out queue using only stack operations.

Idea (inbox and outbox stacks):
    Push new elements onto an inbox stack. To pop or peek, use an outbox
    stack; when the outbox is empty, pour the whole inbox into it, which
    reverses the order so the oldest element is on top. Each element is moved
    at most once, so the cost spreads out to O(1) per operation.

Complexity:
    Time  O(1) amortized per operation — each element is pushed and popped
          at most twice in total.
    Space O(n) — the two stacks.
"""

import random
from collections import deque


class MyQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def _refill(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self) -> int:
        self._refill()
        return self.outbox.pop()

    def peek(self) -> int:
        self._refill()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox


if __name__ == "__main__":
    q = MyQueue()
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    assert q.empty() is False
    q.push(3)  # pushed while the outbox still holds 2
    assert q.pop() == 2
    assert q.pop() == 3
    assert q.empty() is True
    rng = random.Random(232)
    q, ref = MyQueue(), deque()
    for _ in range(1000):
        if ref and rng.random() < 0.4:
            assert q.pop() == ref.popleft()
        else:
            x = rng.randint(0, 99)
            q.push(x)
            ref.append(x)
        assert q.empty() == (not ref)
        if ref:
            assert q.peek() == ref[0]
    print("All tests passed.")
