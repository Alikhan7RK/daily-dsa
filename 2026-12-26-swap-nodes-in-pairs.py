"""LeetCode #24 — Swap Nodes in Pairs (Medium)

Swap every two adjacent nodes of a linked list by changing links, not
values.

Idea (relink each pair behind a dummy):
    Keep prev, the node just before the next pair (a dummy at first). For the
    pair a -> b, point prev at b, b at a, and a at whatever followed b. The
    pair is now b -> a, and a is the new prev for the next pair. A leftover
    single node stays where it is.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def swap_pairs(head):
    dummy = prev = ListNode(0, head)
    while prev.next and prev.next.next:
        a, b = prev.next, prev.next.next
        prev.next, b.next, a.next = b, a, b.next
        prev = a
    return dummy.next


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
    assert to_list(swap_pairs(from_list([1, 2, 3, 4]))) == [2, 1, 4, 3]
    assert to_list(swap_pairs(from_list([]))) == []
    assert to_list(swap_pairs(from_list([1]))) == [1]
    assert to_list(swap_pairs(from_list([1, 2, 3]))) == [2, 1, 3]  # odd length
    head = from_list([1, 2])
    second = head.next
    assert swap_pairs(head) is second  # nodes moved, values untouched
    print("All tests passed.")
