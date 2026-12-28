# Idea: a preorder that visits right before left gives root, right, left;
# reversed, that is exactly left, right, root, the postorder.
# Time: O(n), Space: O(n) for the stack and the output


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


def postorder_traversal(root) -> list[int]:
    values = []
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        values.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return values[::-1]


if __name__ == "__main__":
    assert postorder_traversal(from_level([1, None, 2, 3])) == [3, 2, 1]
    assert postorder_traversal(None) == []
    assert postorder_traversal(from_level([1])) == [1]
    assert postorder_traversal(from_level([1, 2, 3, 4, 5, 6, 7])) == [4, 5, 2, 6, 7, 3, 1]
    print("All tests passed.")
