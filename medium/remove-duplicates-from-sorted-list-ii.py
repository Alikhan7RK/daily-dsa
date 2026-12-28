# Idea: keep prev, the last node known to be unique. If the next node starts a
# run of equal values, skip the whole run; otherwise move prev forward.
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


def delete_duplicates(head):
    dummy = prev = ListNode(0, head)
    while prev.next:
        node = prev.next
        if node.next and node.next.val == node.val:
            while node.next and node.next.val == node.val:
                node = node.next
            prev.next = node.next  # drop the whole run
        else:
            prev = node
    return dummy.next


if __name__ == "__main__":
    import random
    from collections import Counter

    assert to_list(delete_duplicates(from_list([1, 2, 3, 3, 4, 4, 5]))) == [1, 2, 5]
    assert to_list(delete_duplicates(from_list([1, 1, 1, 2, 3]))) == [2, 3]
    assert to_list(delete_duplicates(from_list([1, 1]))) == []
    assert to_list(delete_duplicates(from_list([]))) == []
    rng = random.Random(82)
    for _ in range(300):
        vals = sorted(rng.randint(0, 6) for _ in range(rng.randint(0, 12)))
        counts = Counter(vals)
        expected = [v for v in vals if counts[v] == 1]
        assert to_list(delete_duplicates(from_list(vals))) == expected, vals
    print("All tests passed.")
