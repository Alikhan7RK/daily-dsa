"""LeetCode #160 — Intersection of Two Linked Lists (Easy)

Return the node where two singly linked lists start sharing nodes, or None
if they never meet.

Idea (switch heads at the end):
    Walk one pointer along A and one along B. When a pointer reaches the end
    of its list, send it to the head of the other list. Both pointers then
    travel len(A) + len(B) steps at most, so they line up: they reach the
    shared part at the same moment, or both reach the end (None) together
    when there is no shared part.

Complexity:
    Time  O(m + n) — each pointer walks both lists once.
    Space O(1) — no set of visited nodes.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def get_intersection_node(head_a, head_b):
    p, q = head_a, head_b
    while p is not q:
        p = p.next if p else head_b
        q = q.next if q else head_a
    return p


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


def make(a_vals, b_vals, shared_vals):
    """Build two lists that end in the same shared tail; return (a, b, tail)."""
    shared = from_list(shared_vals)
    heads = []
    for vals in (a_vals, b_vals):
        head = from_list(vals)
        if not head:
            heads.append(shared)
            continue
        tail = head
        while tail.next:
            tail = tail.next
        tail.next = shared
        heads.append(head)
    return heads[0], heads[1], shared


if __name__ == "__main__":
    a, b, shared = make([4, 1], [5, 6, 1], [8, 4, 5])
    assert get_intersection_node(a, b) is shared  # same node, not just same value
    a, b, shared = make([2, 6, 4], [1, 5], [])
    assert get_intersection_node(a, b) is None  # no shared part
    a, b, shared = make([], [1, 2], [3])
    assert get_intersection_node(a, b) is shared  # list A is only the shared part
    a, b, shared = make([7], [], [])
    assert get_intersection_node(a, b) is None  # list B is empty
    print("All tests passed.")
