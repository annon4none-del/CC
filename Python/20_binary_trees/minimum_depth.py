"""Minimum Depth of Binary Tree"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def min_depth_bfs(root):
    if not root:
        return 0
    from collections import deque
    queue = deque([(root, 1)])
    while queue:
        node, depth = queue.popleft()
        if not node.left and not node.right:
            return depth
        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))

def min_depth_dfs_special(root):
    if not root:
        return 0
    if root.left and root.right:
        return 1 + min(min_depth_dfs_special(root.left), min_depth_dfs_special(root.right))
    if root.left:
        return 1 + min_depth_dfs_special(root.left)
    if root.right:
        return 1 + min_depth_dfs_special(root.right)
    return 1

def build_tree_from_list(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

def tree_to_list(root):
    if not root:
        return []
    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left if node.left else None)
            queue.append(node.right if node.right else None)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result