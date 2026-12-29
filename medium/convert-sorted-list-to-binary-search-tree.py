# Idea: build in inorder: the left half's subtree first, then the next list
# node as root, then the right half. The list is read once, front to back.
# Time: O(n), Space: O(log n) for the recursion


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


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def from_level(vals):
    """Build a tree from a LeetCode-style level-order list (None = missing)."""
    if not vals:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


def sorted_list_to_bst(head):
    n, node = 0, head
    while node:
        n += 1
        node = node.next
    current = head

    def build(size):
        nonlocal current
        if size == 0:
            return None
        left = build(size // 2)
        root = TreeNode(current.val, left)
        current = current.next
        root.right = build(size - size // 2 - 1)
        return root

    return build(n)


def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []


def height(node):
    return 1 + max(height(node.left), height(node.right)) if node else 0


def balanced(node):
    if not node:
        return True
    if abs(height(node.left) - height(node.right)) > 1:
        return False
    return balanced(node.left) and balanced(node.right)


if __name__ == "__main__":
    for vals in ([-10, -3, 0, 5, 9], [], [1], [1, 2], list(range(20))):
        root = sorted_list_to_bst(from_list(vals))
        assert inorder(root) == vals, vals
        assert balanced(root), vals
    print("All tests passed.")
