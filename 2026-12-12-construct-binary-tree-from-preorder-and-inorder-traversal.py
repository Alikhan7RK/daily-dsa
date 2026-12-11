"""LeetCode #105 — Construct Binary Tree from Preorder and Inorder Traversal (Medium)

Rebuild a binary tree from its preorder and inorder traversals. All values are
unique.

Idea (preorder gives the root, inorder gives the split):
    The next unused preorder value is always the root of the subtree being
    built. Its position in the inorder list splits that list into the left
    subtree and the right subtree. Build the left side first, since preorder
    lists it first. A hash map from value to inorder index makes each split
    O(1).

Complexity:
    Time  O(n) — each node is created once with an O(1) lookup.
    Space O(n) — the index map, plus O(h) recursion stack.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(preorder: list[int], inorder: list[int]):
    index = {val: i for i, val in enumerate(inorder)}
    roots = iter(preorder)

    def build(lo: int, hi: int):
        """Build the subtree whose inorder values are inorder[lo:hi]."""
        if lo == hi:
            return None
        node = TreeNode(next(roots))
        mid = index[node.val]
        node.left = build(lo, mid)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(inorder))


def to_tuple(node):
    """Nested (val, left, right) form, so whole trees can be compared."""
    return (node.val, to_tuple(node.left), to_tuple(node.right)) if node else None


if __name__ == "__main__":
    assert to_tuple(build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == (
        3,
        (9, None, None),
        (20, (15, None, None), (7, None, None)),
    )
    assert to_tuple(build_tree([-1], [-1])) == (-1, None, None)
    assert build_tree([], []) is None
    # Same preorder, different inorder: a left chain and a right chain.
    assert to_tuple(build_tree([1, 2, 3], [3, 2, 1])) == (1, (2, (3, None, None), None), None)
    assert to_tuple(build_tree([1, 2, 3], [1, 2, 3])) == (1, None, (2, None, (3, None, None)))
    print("All tests passed.")
