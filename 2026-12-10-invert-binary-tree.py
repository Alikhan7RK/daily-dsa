"""LeetCode #226 — Invert Binary Tree (Easy)

Mirror a binary tree: swap every node's left and right children.

Idea (recursion / DFS):
    Inverting a tree means swapping the root's two subtrees and inverting each
    of them. Recursion does exactly that, and an empty tree is already
    inverted, which ends the recursion.

Complexity:
    Time  O(n) — every node is visited once.
    Space O(h) — recursion stack, h = tree height (O(n) worst case).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invert_tree(root):
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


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


def to_level(root):
    out, queue = [], [root]
    for node in queue:
        out.append(node.val if node else None)
        if node:
            queue += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    assert to_level(invert_tree(from_level([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert to_level(invert_tree(from_level([2, 1, 3]))) == [2, 3, 1]
    assert invert_tree(None) is None
    assert to_level(invert_tree(from_level([1, 2]))) == [1, None, 2]
    print("All tests passed.")
