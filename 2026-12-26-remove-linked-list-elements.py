"""LeetCode #203 — Remove Linked List Elements (Easy)

Remove every node whose value equals val and return the new head.

Idea (dummy head):
    Removing a node means pointing its predecessor past it. The head has no
    predecessor, so put a dummy node in front of it; then every node, the head
    included, is removed the same way. Only advance when the next node is
    kept, so runs of matching nodes are all removed.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_elements(head, val: int):
    dummy = ListNode(0, head)
    node = dummy
    while node.next:
        if node.next.val == val:
            node.next = node.next.next
        else:
            node = node.next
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
    assert to_list(remove_elements(from_list([1, 2, 6, 3, 4, 5, 6]), 6)) == [1, 2, 3, 4, 5]
    assert to_list(remove_elements(from_list([]), 1)) == []
    assert to_list(remove_elements(from_list([7, 7, 7, 7]), 7)) == []  # all removed
    assert to_list(remove_elements(from_list([7, 1, 7]), 7)) == [1]  # head and tail
    assert to_list(remove_elements(from_list([1, 2]), 3)) == [1, 2]
    print("All tests passed.")
