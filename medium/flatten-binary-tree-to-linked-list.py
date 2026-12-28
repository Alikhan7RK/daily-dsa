# Idea: at a node with a left subtree, hang its right subtree after the
# rightmost node of the left one, move the left subtree right, and go on.
# Time: O(n), Space: O(1)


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


def flatten(root) -> None:
    node = root
    while node:
        if node.left:
            tail = node.left
            while tail.right:
                tail = tail.right
            tail.right = node.right
            node.right = node.left
            node.left = None
        node = node.right


def preorder(node):
    return [node.val] + preorder(node.left) + preorder(node.right) if node else []


def chain_values(node):
    out = []
    while node:
        assert node.left is None
        out.append(node.val)
        node = node.right
    return out


if __name__ == "__main__":
    for vals in ([1, 2, 5, 3, 4, None, 6], [], [0], [1, 2, None, 3], list(range(1, 16))):
        root = from_level(vals)
        expected = preorder(root)
        flatten(root)
        assert chain_values(root) == expected, vals
    print("All tests passed.")
