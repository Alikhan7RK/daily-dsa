# Idea: pop a node, record it, then push its right child before its left one,
# so the left subtree comes off the stack (and is visited) first.
# Time: O(n), Space: O(h) for the stack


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


def preorder_traversal(root) -> list[int]:
    values = []
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        values.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return values


if __name__ == "__main__":
    assert preorder_traversal(from_level([1, None, 2, 3])) == [1, 2, 3]
    assert preorder_traversal(None) == []
    assert preorder_traversal(from_level([1])) == [1]
    assert preorder_traversal(from_level([1, 2, 3, 4, 5, 6, 7])) == [1, 2, 4, 5, 3, 6, 7]
    print("All tests passed.")
