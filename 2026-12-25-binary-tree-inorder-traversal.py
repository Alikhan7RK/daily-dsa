"""LeetCode #94 — Binary Tree Inorder Traversal (Easy)

Return the values of a binary tree in inorder: left subtree, node, right
subtree.

Idea (iterative with a stack):
    The recursive version is three lines; doing it with an explicit stack
    shows what the recursion does. Go left as far as possible, pushing every
    node on the way. Pop a node: everything to its left is done, so record it,
    then repeat the same steps for its right subtree.

Complexity:
    Time  O(n) — each node is pushed and popped once.
    Space O(h) — the stack holds at most one path, h is the tree height.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder_traversal(root) -> list[int]:
    values = []
    stack = []
    node = root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        values.append(node.val)
        node = node.right
    return values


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


if __name__ == "__main__":
    assert inorder_traversal(from_level([1, None, 2, 3])) == [1, 3, 2]
    assert inorder_traversal(None) == []
    assert inorder_traversal(from_level([1])) == [1]
    # Inorder of a binary search tree is sorted.
    assert inorder_traversal(from_level([4, 2, 6, 1, 3, 5, 7])) == [1, 2, 3, 4, 5, 6, 7]
    assert inorder_traversal(from_level([1, 2, None, 3])) == [3, 2, 1]  # left chain
    print("All tests passed.")
