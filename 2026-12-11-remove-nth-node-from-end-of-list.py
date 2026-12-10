"""LeetCode #19 — Remove Nth Node From End of List (Medium)

Remove the n-th node from the end of a linked list and return its head, in
one pass.

Idea (two pointers n apart, with a dummy head):
    Start both pointers at a dummy node before the head and move the fast one
    n steps ahead. Then move both until fast reaches the last node: slow is
    now just before the node to delete, so skip over it. The dummy handles
    removing the head itself.

Complexity:
    Time  O(L) — one pass over a list of length L.
    Space O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_nth_from_end(head, n: int):
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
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
    assert to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert remove_nth_from_end(from_list([1]), 1) is None
    assert to_list(remove_nth_from_end(from_list([1, 2]), 1)) == [1]
    assert to_list(remove_nth_from_end(from_list([1, 2]), 2)) == [2]
    assert to_list(remove_nth_from_end(from_list([1, 2, 3]), 3)) == [2, 3]
    print("All tests passed.")
