"""LeetCode #92 — Reverse Linked List II (Medium)

Reverse the nodes from position left to position right (1-indexed) in one
pass, and return the head.

Idea (move nodes to the front of the section):
    Walk to prev, the node just before position left (a dummy if left is 1).
    The node after prev becomes the tail of the reversed section. Then, right
    - left times, take the node right after that tail and move it to just
    after prev. Each move puts one more node at the front, which reverses the
    section in place.

Complexity:
    Time  O(n) — one walk to the section and one pass through it.
    Space O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_between(head, left: int, right: int):
    dummy = prev = ListNode(0, head)
    for _ in range(left - 1):
        prev = prev.next
    tail = prev.next
    for _ in range(right - left):
        moved = tail.next
        tail.next = moved.next
        moved.next = prev.next
        prev.next = moved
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
    assert to_list(reverse_between(from_list([1, 2, 3, 4, 5]), 2, 4)) == [1, 4, 3, 2, 5]
    assert to_list(reverse_between(from_list([5]), 1, 1)) == [5]
    assert to_list(reverse_between(from_list([3, 5]), 1, 2)) == [5, 3]  # whole list
    for n in range(1, 7):
        for left in range(1, n + 1):
            for right in range(left, n + 1):
                vals = list(range(n))
                expected = vals[:left - 1] + vals[left - 1:right][::-1] + vals[right:]
                got = to_list(reverse_between(from_list(vals), left, right))
                assert got == expected, (n, left, right)
    print("All tests passed.")
