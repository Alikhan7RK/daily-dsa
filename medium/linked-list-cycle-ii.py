# Idea: slow and fast pointers meet inside the cycle; then pointers from the
# head and from that meeting point, one step each, meet at the cycle's start.
# Time: O(n), Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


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


def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            p = head
            while p is not slow:
                p = p.next
                slow = slow.next
            return p
    return None


def build(vals, pos):
    nodes = [ListNode(v) for v in vals]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return (nodes[0] if nodes else None), nodes


if __name__ == "__main__":
    head, nodes = build([3, 2, 0, -4], 1)
    assert detect_cycle(head) is nodes[1]
    head, nodes = build([1, 2], 0)
    assert detect_cycle(head) is nodes[0]
    head, nodes = build([1], -1)
    assert detect_cycle(head) is None
    for n in range(1, 12):
        for pos in range(-1, n):
            head, nodes = build(list(range(n)), pos)
            assert detect_cycle(head) is (nodes[pos] if pos >= 0 else None), (n, pos)
    print("All tests passed.")
