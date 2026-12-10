"""LeetCode #206 — Reverse Linked List (Easy)

Reverse a singly linked list and return the new head.

Idea (iterative pointer reversal):
    Walk the list with two pointers: prev (the reversed part so far) and curr.
    For each node, save its next, point it back at prev, then step both
    pointers forward. When curr runs off the end, prev is the new head.

Complexity:
    Time  O(n) — each node is visited once.
    Space O(1) — links are rewired in place.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev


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
    assert to_list(reverse_list(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(from_list([1, 2]))) == [2, 1]
    assert reverse_list(None) is None
    assert to_list(reverse_list(from_list([7]))) == [7]
    print("All tests passed.")
