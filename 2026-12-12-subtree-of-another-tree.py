"""LeetCode #572 — Subtree of Another Tree (Easy)

Return True if some node of root, together with all its descendants, is
identical to the tree sub_root.

Idea (same-tree check at every node):
    A subtree match has to start at some node of root, so try each one. At
    every node, run the same-tree comparison against sub_root; if it fails,
    look in the left and right children. The comparison requires both trees to
    end together, so a partial match with extra descendants does not count.

Complexity:
    Time  O(n * m) — up to m comparisons at each of the n nodes, worst case.
    Space O(h) — recursion stack, h = height of root.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p, q) -> bool:
    if not p or not q:
        return p is q
    return (
        p.val == q.val
        and is_same_tree(p.left, q.left)
        and is_same_tree(p.right, q.right)
    )


def is_subtree(root, sub_root) -> bool:
    if is_same_tree(root, sub_root):
        return True
    if not root:
        return False
    return is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)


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
    assert is_subtree(from_level([3, 4, 5, 1, 2]), from_level([4, 1, 2])) is True
    # The 4-1-2 part has an extra node 0 below the 2, so it is not a match.
    assert is_subtree(
        from_level([3, 4, 5, 1, 2, None, None, None, None, 0]), from_level([4, 1, 2])
    ) is False
    assert is_subtree(from_level([1, 1]), from_level([1])) is True
    assert is_subtree(from_level([1, 2, 3]), from_level([1, 2, 3])) is True
    assert is_subtree(from_level([1]), from_level([1, 2])) is False
    print("All tests passed.")
