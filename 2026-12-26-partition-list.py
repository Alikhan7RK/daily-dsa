"""LeetCode #86 — Partition List (Medium)

Rearrange a linked list so all nodes with values less than x come before
the nodes with values x or more, keeping the original order within each part.

Idea (two lists, then join them):
    Walk the list once and move each node to the end of one of two new lists,
    "before" (< x) or "after" (>= x), each with its own dummy head. Appending
    keeps the original order. Join before's tail to after's head, and end the
    after list so no old link creates a cycle.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — nodes are relinked, not copied.
"""

import random


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def partition(head, x: int):
    before = before_tail = ListNode()
    after = after_tail = ListNode()
    while head:
        if head.val < x:
            before_tail.next = head
            before_tail = head
        else:
            after_tail.next = head
            after_tail = head
        head = head.next
    after_tail.next = None
    before_tail.next = after.next
    return before.next


def from_list(vals):
    head = None
    for v in reversed(vals):
        head = ListNode(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    assert to_list(partition(from_list([1, 4, 3, 2, 5, 2]), 3)) == [1, 2, 2, 4, 3, 5]
    assert to_list(partition(from_list([2, 1]), 2)) == [1, 2]
    assert to_list(partition(from_list([]), 0)) == []
    assert to_list(partition(from_list([5, 6]), 1)) == [5, 6]  # nothing smaller
    rng = random.Random(86)
    for _ in range(300):
        vals = [rng.randint(0, 6) for _ in range(rng.randint(0, 10))]
        x = rng.randint(0, 6)
        expected = [v for v in vals if v < x] + [v for v in vals if v >= x]
        assert to_list(partition(from_list(vals), x)) == expected, (vals, x)
    print("All tests passed.")
