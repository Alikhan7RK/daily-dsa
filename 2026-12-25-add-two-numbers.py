"""LeetCode #2 — Add Two Numbers (Medium)

Two non-negative integers are stored as linked lists of digits in reverse
order (ones digit first). Return their sum in the same form.

Idea (digit by digit with a carry):
    The ones digits come first, which is exactly the order used when adding on
    paper. Walk both lists together, add the two digits and the carry, append
    total % 10 to the result and carry total // 10. A shorter list counts as
    0, and a final carry becomes one more node. A dummy head avoids a special
    case for the first node.

Complexity:
    Time  O(max(m, n)) — one step per digit of the longer number.
    Space O(max(m, n)) — for the result list.
"""

import random


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def add_two_numbers(l1, l2):
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        total = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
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


def from_int(x):
    return from_list([int(d) for d in reversed(str(x))])


def to_int(head):
    return int("".join(str(d) for d in reversed(to_list(head))))


if __name__ == "__main__":
    assert to_list(add_two_numbers(from_list([2, 4, 3]), from_list([5, 6, 4]))) == [7, 0, 8]
    assert to_list(add_two_numbers(from_list([0]), from_list([0]))) == [0]
    assert to_list(add_two_numbers(from_list([9] * 7), from_list([9] * 4))) == [
        8, 9, 9, 9, 0, 0, 0, 1  # the final carry adds a digit
    ]
    rng = random.Random(2)
    for _ in range(300):
        x, y = rng.randint(0, 10**6), rng.randint(0, 10**9)
        assert to_int(add_two_numbers(from_int(x), from_int(y))) == x + y, (x, y)
    print("All tests passed.")
