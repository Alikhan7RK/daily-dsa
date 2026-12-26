"""LeetCode #61 — Rotate List (Medium)

Rotate a linked list to the right by k places.

Idea (close the ring, then cut it):
    Find the length n and the tail, and link the tail to the head to make a
    ring. Rotating by k is the same as rotating by k % n. The new tail is
    n - k % n - 1 steps from the old head; the node after it is the new head.
    Cut the ring there.

Complexity:
    Time  O(n) — one pass for the length, at most one more to the cut.
    Space O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def rotate_right(head, k: int):
    if not head or not head.next:
        return head
    n, tail = 1, head
    while tail.next:
        tail = tail.next
        n += 1
    tail.next = head  # close the ring
    new_tail = head
    for _ in range(n - k % n - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head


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
    assert to_list(rotate_right(from_list([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3]
    assert to_list(rotate_right(from_list([0, 1, 2]), 4)) == [2, 0, 1]  # k > n
    assert to_list(rotate_right(from_list([]), 3)) == []
    assert to_list(rotate_right(from_list([1, 2]), 2)) == [1, 2]  # full turn
    for n in range(1, 7):
        for k in range(0, 15):
            vals = list(range(n))
            expected = vals[-(k % n):] + vals[:-(k % n)] if k % n else vals
            assert to_list(rotate_right(from_list(vals), k)) == expected, (n, k)
    print("All tests passed.")
