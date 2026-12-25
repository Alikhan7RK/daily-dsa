"""LeetCode #83 — Remove Duplicates from Sorted List (Easy)

Delete duplicates from a sorted linked list so each value appears once.

Idea (skip equal next nodes):
    In a sorted list, duplicates sit next to each other. Walk the list: while
    the next node has the same value as the current one, unlink it by pointing
    past it. Only move forward once the next value is different, so a run of
    three or more equal values is fully removed.

Complexity:
    Time  O(n) — each node is looked at once.
    Space O(1) — the list is changed in place.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def delete_duplicates(head):
    node = head
    while node and node.next:
        if node.next.val == node.val:
            node.next = node.next.next
        else:
            node = node.next
    return head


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
    assert to_list(delete_duplicates(from_list([1, 1, 2]))) == [1, 2]
    assert to_list(delete_duplicates(from_list([1, 1, 2, 3, 3]))) == [1, 2, 3]
    assert to_list(delete_duplicates(from_list([1, 1, 1]))) == [1]  # long run
    assert to_list(delete_duplicates(from_list([1, 2, 3]))) == [1, 2, 3]
    assert to_list(delete_duplicates(from_list([]))) == []
    print("All tests passed.")
