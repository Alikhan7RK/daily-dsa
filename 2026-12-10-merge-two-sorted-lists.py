"""LeetCode #21 — Merge Two Sorted Lists (Easy)

Merge two sorted linked lists into one sorted list by splicing their nodes
together, and return its head.

Idea (two pointers with a dummy head):
    Start from a dummy node so there's no special case for the first element.
    Repeatedly attach the smaller of the two current nodes and advance that
    list. When one list runs out, attach the rest of the other as-is.

Complexity:
    Time  O(n + m) — each node is attached once.
    Space O(1) — existing nodes are reused.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_lists(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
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
    assert to_list(merge_two_lists(from_list([1, 2, 4]), from_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert merge_two_lists(None, None) is None
    assert to_list(merge_two_lists(None, from_list([0]))) == [0]
    assert to_list(merge_two_lists(from_list([5, 6]), from_list([1, 2]))) == [1, 2, 5, 6]
    print("All tests passed.")
