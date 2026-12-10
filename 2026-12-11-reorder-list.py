"""LeetCode #143 — Reorder List (Medium)

Reorder L0 -> L1 -> ... -> Ln into L0 -> Ln -> L1 -> Ln-1 -> ... in place.

Idea (find middle, reverse second half, merge):
    Use slow/fast pointers to find the middle and cut the list there. Reverse
    the second half, so its nodes come in the order Ln, Ln-1, .... Then
    interleave the two halves one node at a time.

Complexity:
    Time  O(n) — three linear passes.
    Space O(1) — links are rewired in place.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reorder_list(head) -> None:
    if not head or not head.next:
        return
    # 1. Find the middle (end of the first half).
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    # 2. Cut and reverse the second half.
    prev, curr = None, slow.next
    slow.next = None
    while curr:
        curr.next, prev, curr = prev, curr, curr.next
    # 3. Interleave the halves.
    first, second = head, prev
    while second:
        first_next, second_next = first.next, second.next
        first.next = second
        second.next = first_next
        first, second = first_next, second_next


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


def reordered(vals):
    head = from_list(vals)
    reorder_list(head)
    return to_list(head)


if __name__ == "__main__":
    assert reordered([1, 2, 3, 4]) == [1, 4, 2, 3]
    assert reordered([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]
    assert reordered([1]) == [1]
    assert reordered([1, 2]) == [1, 2]
    assert reordered([]) == []
    print("All tests passed.")
