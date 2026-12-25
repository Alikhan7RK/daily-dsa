"""LeetCode #876 — Middle of the Linked List (Easy)

Return the middle node of a linked list. With two middle nodes, return the
second one.

Idea (slow and fast pointers):
    Move slow one step and fast two steps at a time. When fast reaches the end,
    slow has covered half the distance, so it is at the middle. Stopping when
    fast or fast.next is None gives the second middle for even lengths.

Complexity:
    Time  O(n) — fast walks the list once.
    Space O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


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
    assert to_list(middle_node(from_list([1, 2, 3, 4, 5]))) == [3, 4, 5]
    assert to_list(middle_node(from_list([1, 2, 3, 4, 5, 6]))) == [4, 5, 6]  # second middle
    assert to_list(middle_node(from_list([1]))) == [1]
    assert to_list(middle_node(from_list([1, 2]))) == [2]
    print("All tests passed.")
