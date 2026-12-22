"""
Binary Tree - Maximum Depth of Binary Tree
Problem: Given the root of a binary tree, find its maximum depth.
The maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: 3

Example 2:
Input: root = [1,null,2]
Output: 2

Algorithm (Recursive Approach):
- max_depth(node) = 1 + max(max_depth(node.left), max_depth(node.right))
- Base case: if node is None, return 0

Algorithm (Iterative Approach using BFS):
- Use level-order traversal (BFS), count the number of levels
- Each level represents one unit of depth

Time Complexity: O(n) - visit each node once
Space Complexity: O(n) - for recursion stack or queue

Note: This is problem 104 from LeetCode.
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth_recursive(root):
    """
    Find maximum depth using recursive approach.
    
    Args:
        root (TreeNode): Root of binary tree
        
    Returns:
        int: Maximum depth
        
    Time Complexity: O(n)
    Space Complexity: O(n) - recursion stack (height of tree)
    """
    if not root:
        return 0
    return 1 + max(max_depth_recursive(root.left), max_depth_recursive(root.right))


def max_depth_bfs(root):
    """
    Find maximum depth using BFS (level-order traversal).
    
    Args:
        root (TreeNode): Root of binary tree
        
    Returns:
        int: Maximum depth
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for queue
    """
    if not root:
        return 0
    
    depth = 0
    queue = [root]
    
    while queue:
        depth += 1
        level_size = len(queue)
        
        for _ in range(level_size):
            node = queue.pop(0)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    
    return depth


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
    Convert binary tree to level-order list representation.
    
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
    
    while result and result[-1] is None:
        result.pop()
    
    return result


if __name__ == "__main__":
    # Test case 1: [3,9,20,null,null,15,7] -> depth 3
    root1 = build_tree_from_list([3, 9, 20, None, None, 15, 7])
    result1_recursive = max_depth_recursive(root1)
    result1_bfs = max_depth_bfs(root1)
    print(f"Tree: [3,9,20,null,null,15,7]")
    print(f"  Recursive: {result1_recursive}")
    print(f"  BFS: {result1_bfs}")
    assert result1_recursive == result1_bfs == 3
    
    # Test case 2: [1,null,2] -> depth 2
    root2 = build_tree_from_list([1, None, 2])
    result2 = max_depth_recursive(root2)
    print(f"\nTree: [1,null,2]")
    print(f"  Recursive: {result2}")
    assert result2 == 2
    
    # Test empty tree
    assert max_depth_recursive(None) == 0
    assert max_depth_bfs(None) == 0
    
    # Test single node
    single = build_tree_from_list([1])
    assert max_depth_recursive(single) == 1
    assert max_depth_bfs(single) == 1
    
    print("\nAll maximum depth tests passed!")
