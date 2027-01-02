# Idea: prune the children first; a node whose subtrees are now empty and whose
# own value is 0 contains no 1, so it is removed as well.
# Time: O(n), Space: O(h) for the recursion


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


def prune_tree(root):
    if not root:
        return None
    root.left = prune_tree(root.left)
    root.right = prune_tree(root.right)
    if root.val == 0 and not root.left and not root.right:
        return None
    return root


def to_level(root):
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        out.append(node.val if node else None)
        if node:
            queue += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    assert to_level(prune_tree(from_level([1, None, 0, 0, 1]))) == [1, None, 0, None, 1]
    assert to_level(prune_tree(from_level([1, 0, 1, 0, 0, 0, 1]))) == [1, None, 1, None, 1]
    assert to_level(prune_tree(from_level([1, 1, 0, 1, 1, 0, 1, 0]))) == [1, 1, 0, 1, 1, None, 1]
    assert prune_tree(from_level([0, 0, 0])) is None
    print("All tests passed.")
