# Idea: cousins are on the same level with different parents. One BFS records
# each value's depth and parent; then compare the two entries.
# Time: O(n), Space: O(n)

from collections import deque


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


def is_cousins(root, x: int, y: int) -> bool:
    info = {root.val: (0, None)}
    queue = deque([root])
    while queue:
        node = queue.popleft()
        depth = info[node.val][0]
        for child in (node.left, node.right):
            if child:
                info[child.val] = (depth + 1, node.val)
                queue.append(child)
    (dx, px), (dy, py) = info[x], info[y]
    return dx == dy and px != py


if __name__ == "__main__":
    assert is_cousins(from_level([1, 2, 3, 4]), 4, 3) is False  # different depths
    assert is_cousins(from_level([1, 2, 3, None, 4, None, 5]), 5, 4) is True
    assert is_cousins(from_level([1, 2, 3, None, 4]), 2, 3) is False  # siblings
    print("All tests passed.")
