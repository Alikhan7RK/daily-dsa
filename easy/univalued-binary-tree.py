# Idea: the tree is univalued when every node holds the root's value, so walk
# all nodes and stop at the first one that differs.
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


def is_unival_tree(root) -> bool:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.val != root.val:
            return False
        stack.extend(child for child in (node.left, node.right) if child)
    return True


if __name__ == "__main__":
    assert is_unival_tree(from_level([1, 1, 1, 1, 1, None, 1])) is True
    assert is_unival_tree(from_level([2, 2, 2, 5, 2])) is False
    assert is_unival_tree(from_level([7])) is True
    assert is_unival_tree(from_level([3, None, 3, None, 4])) is False  # deep mismatch
    print("All tests passed.")
