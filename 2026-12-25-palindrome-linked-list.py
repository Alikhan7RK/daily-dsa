"""LeetCode #234 — Palindrome Linked List (Easy)

Return True if the values of a singly linked list read the same forwards and
backwards.

Idea (reverse the second half):
    Find the middle with slow and fast pointers (fast moves two steps per
    step of slow). Reverse the list from the middle on, then walk from the
    head and from the new end of the reversed half together, comparing
    values. With an odd length the middle node ends up in the reversed half
    and is compared with itself, which is harmless. Note: this changes the
    input list.

Complexity:
    Time  O(n) — find the middle, reverse half, compare half.
    Space O(1) — no copy of the values.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def is_palindrome(head) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    prev = None
    while slow:
        nxt = slow.next
        slow.next = prev
        prev = slow
        slow = nxt
    left, right = head, prev
    while right:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True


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
    assert is_palindrome(from_list([1, 2, 2, 1])) is True
    assert is_palindrome(from_list([1, 2])) is False
    assert is_palindrome(from_list([1])) is True
    assert is_palindrome(from_list([])) is True
    assert is_palindrome(from_list([1, 2, 1])) is True  # odd length
    assert is_palindrome(from_list([1, 2, 3, 2, 1])) is True
    assert is_palindrome(from_list([1, 2, 3, 1])) is False
    print("All tests passed.")
