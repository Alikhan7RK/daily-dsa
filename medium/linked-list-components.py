# Idea: walk the list and count the nodes that are in nums while the next node
# is not (or the list ends); each such node closes exactly one component.
# Time: O(n), Space: O(len(nums)) for the set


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


def num_components(head, nums: list[int]) -> int:
    wanted = set(nums)
    count = 0
    node = head
    while node:
        if node.val in wanted and (not node.next or node.next.val not in wanted):
            count += 1
        node = node.next
    return count


if __name__ == "__main__":
    assert num_components(from_list([0, 1, 2, 3]), [0, 1, 3]) == 2
    assert num_components(from_list([0, 1, 2, 3, 4]), [0, 3, 1, 4]) == 2
    assert num_components(from_list([0, 1, 2]), [1]) == 1
    assert num_components(from_list([0, 1, 2]), []) == 0
    print("All tests passed.")
