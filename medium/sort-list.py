# Idea: merge sort suits linked lists: split at the middle with slow and fast
# pointers, sort both halves, and merge them by relinking nodes.
# Time: O(n log n), Space: O(log n) for the recursion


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


def sort_list(head):
    if not head or not head.next:
        return head
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None
    left, right = sort_list(head), sort_list(second)
    dummy = tail = ListNode()
    while left and right:
        if left.val <= right.val:
            tail.next, left = left, left.next
        else:
            tail.next, right = right, right.next
        tail = tail.next
    tail.next = left or right
    return dummy.next


if __name__ == "__main__":
    import random

    assert to_list(sort_list(from_list([4, 2, 1, 3]))) == [1, 2, 3, 4]
    assert to_list(sort_list(from_list([-1, 5, 3, 4, 0]))) == [-1, 0, 3, 4, 5]
    assert to_list(sort_list(from_list([]))) == []
    rng = random.Random(148)
    for _ in range(300):
        vals = [rng.randint(-9, 9) for _ in range(rng.randint(0, 25))]
        assert to_list(sort_list(from_list(vals))) == sorted(vals), vals
    print("All tests passed.")
