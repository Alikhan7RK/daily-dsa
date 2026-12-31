# Idea: walk to depth - 1, give each node two new val nodes and hang the old
# left/right subtrees under them; depth 1 makes a new root.
# Time: O(n), Space: O(w) for one level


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


def add_one_row(root, val: int, depth: int):
    if depth == 1:
        return TreeNode(val, left=root)
    level = [root]
    for _ in range(depth - 2):
        level = [child for node in level for child in (node.left, node.right) if child]
    for node in level:
        node.left = TreeNode(val, left=node.left)
        node.right = TreeNode(val, right=node.right)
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
    assert to_level(add_one_row(from_level([4, 2, 6, 3, 1, 5]), 1, 2)) == [
        4, 1, 1, 2, None, None, 6, 3, 1, 5
    ]
    assert to_level(add_one_row(from_level([4, 2, None, 3, 1]), 1, 3)) == [
        4, 2, None, 1, 1, 3, None, None, 1
    ]
    assert to_level(add_one_row(from_level([1]), 5, 1)) == [5, 1]  # new root
    print("All tests passed.")
