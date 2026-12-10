"""LeetCode #141 — Linked List Cycle (Easy)

Return True if following next pointers from head ever revisits a node.

Idea (Floyd's fast & slow pointers):
    Move a slow pointer one step and a fast pointer two steps at a time. If
    there's no cycle, fast reaches the end. If there is one, fast laps slow
    inside the loop and they land on the same node.

Complexity:
    Time  O(n) — fast catches slow within one lap of the cycle.
    Space O(1) — just two pointers, no visited set.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def build(vals, pos):
    """Build a list; link the tail to index pos (-1 = no cycle)."""
    nodes = [ListNode(v) for v in vals]
    for x, y in zip(nodes, nodes[1:]):
        x.next = y
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    assert has_cycle(build([3, 2, 0, -4], 1))
    assert has_cycle(build([1, 2], 0))
    assert not has_cycle(build([1], -1))
    assert has_cycle(build([1], 0))
    assert not has_cycle(None)
    print("All tests passed.")
