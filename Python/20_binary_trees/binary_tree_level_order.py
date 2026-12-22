"""
Binary Tree - Binary Tree Level Order Traversal
Problem: Given the root of a binary tree, return the level order traversal of its nodes' values. 
(ie, from left to right, level by level).

Example:
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]

Algorithm (BFS - Breadth-First Search using Queue):
- Initialize queue with root node
- While queue is not empty:
  - Process current level: for each node in current level, add its value to current level list
  - Add children of current nodes to queue for next level
  - Add current level list to result

Time Complexity: O(n) - visit each node once
Space Complexity: O(n) - for queue (up to n/2 nodes at last level)

Algorithm (DFS - Depth-First Search alternative):
- Use pre-order traversal with depth tracking
- Append node value to result[depth]
- Time: O(n), Space: O(n) for recursion stack

Note: This is problem 102 from LeetCode.
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order_bfs(root):
    """
    Level order traversal using BFS (iterative with queue).
    
    Args:
        root (TreeNode): Root of binary tree
        
    Returns:
        list[list[int]]: Level order traversal results
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for queue
    """
    if not root:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        level_size = len(queue)
        current_level = []
        
        for _ in range(level_size):
            node = queue.pop(0)
            current_level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(current_level)
    
    return result


def level_order_dfs(root):
    """
    Level order traversal using DFS (recursive with depth tracking).
    
    Args:
        root (TreeNode): Root of binary tree
        
    Returns:
        list[list[int]]: Level order traversal results
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for recursion stack
    """
    result = []
    
    def dfs(node, depth):
        if not node:
            return
        
        # Ensure result has a list for this depth
        if depth == len(result):
            result.append([])
        
        result[depth].append(node.val)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)
    
    dfs(root, 0)
    return result


def build_tree_from_list(values):
    """
    Build binary tree from level-order list representation.
    
    Args:
        values (list): Level-order traversal with None for missing nodes
        
    Returns:
        TreeNode: Root of constructed tree, or None if empty
    """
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
    """
    Convert binary tree to level-order list representation (including None for missing nodes).
    
    Args:
        root (TreeNode): Root of binary tree
        
    Returns:
        list: Level-order traversal list
    """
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
    
    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()
    
    return result


if __name__ == "__main__":
    # Test case: [3,9,20,null,null,15,7]
    root = build_tree_from_list([3, 9, 20, None, None, 15, 7])
    
    bfs_result = level_order_bfs(root)
    dfs_result = level_order_dfs(root)
    tree_list = tree_to_list(root)
    
    print(f"Tree: {tree_list}")
    print(f"BFS: {bfs_result}")
    print(f"DFS: {dfs_result}")
    assert bfs_result == dfs_result == [[3], [9, 20], [15, 7]]
    
    # Test empty tree
    assert level_order_bfs(None) == []
    assert level_order_dfs(None) == []
    
    # Test single node
    single = build_tree_from_list([1])
    assert level_order_bfs(single) == [[1]]
    assert level_order_dfs(single) == [[1]]
    
    print("\nAll level order traversal tests passed!")
