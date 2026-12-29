# Idea: digits come most significant first, so stack both lists, pop and add
# with a carry, and put each new digit in front of the result.
# Time: O(m + n), Space: O(m + n)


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


def add_two_numbers(l1, l2):
    s1, s2 = to_list(l1), to_list(l2)
    head = None
    carry = 0
    while s1 or s2 or carry:
        total = carry + (s1.pop() if s1 else 0) + (s2.pop() if s2 else 0)
        carry, digit = divmod(total, 10)
        head = ListNode(digit, head)
    return head


if __name__ == "__main__":
    import random

    assert to_list(add_two_numbers(from_list([7, 2, 4, 3]), from_list([5, 6, 4]))) == [7, 8, 0, 7]
    assert to_list(add_two_numbers(from_list([2, 4, 3]), from_list([5, 6, 4]))) == [8, 0, 7]
    assert to_list(add_two_numbers(from_list([0]), from_list([0]))) == [0]
    assert to_list(add_two_numbers(from_list([9, 9]), from_list([1]))) == [1, 0, 0]
    rng = random.Random(445)
    for _ in range(300):
        a, b = rng.randint(0, 10**8), rng.randint(0, 10**5)
        l1 = from_list([int(d) for d in str(a)])
        l2 = from_list([int(d) for d in str(b)])
        assert to_list(add_two_numbers(l1, l2)) == [int(d) for d in str(a + b)], (a, b)
    print("All tests passed.")
