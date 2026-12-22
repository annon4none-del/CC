"""
Binary Tree - Symmetric Tree
Problem: Given the root of a binary tree, check whether it is a mirror of itself 
(ie, symmetric around its center).

Example 1:
Input: root = [1,2,2,3,4,4,3]
Output: true

Example 2:
Input: root = [1,2,2,null,3,null,3]
Output: false

Algorithm (Recursive Approach):
- Define a helper function is_mirror(left, right) that checks if two trees are mirror images
- Base cases: both null -> true; one null -> false
- Recursive case: values must be equal, and left.right must mirror right.left, and left.left must mirror right.right

Algorithm (Iterative Approach using Queue):
- Use a queue to compare pairs of nodes
- Initially enqueue root.left and root.right
- While queue is not empty: dequeue two nodes, compare them, enqueue their children in cross order

Time Complexity: O(n) - visit each node once
Space Complexity: O(n) - for recursion stack or queue in worst case

Note: This is problem 101 from LeetCode.
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_symmetric_recursive(root):
    """
    Check if binary tree is symmetric using recursive approach.
    
    Args:
        root (TreeNode): Root of binary tree
        
    Returns:
        bool: True if tree is symmetric
        
    Time Complexity: O(n)
    Space Complexity: O(n) - recursion stack
    """
    def is_mirror(left, right):
        if not left and not right:
            return True
        if not left or not right:
            return False
        return (left.val == right.val and 
                is_mirror(left.left, right.right) and 
                is_mirror(left.right, right.left))
    
    if not root:
        return True
    return is_mirror(root.left, root.right)


def is_symmetric_iterative(root):
    """
    Check if binary tree is symmetric using iterative approach.
    
    Args:
        root (TreeNode): Root of binary tree
        
    Returns:
        bool: True if tree is symmetric
        
    Time Complexity: O(n)
    Space Complexity: O(n) - queue
    """
    if not root:
        return True
    
    from collections import deque
    queue = deque([(root.left, root.right)])
    
    while queue:
        left, right = queue.popleft()
        
        if not left and not right:
            continue
        if not left or not right:
            return False
        if left.val != right.val:
            return False
        
        # Enqueue children in cross order for mirror checking
        queue.append((left.left, right.right))
        queue.append((left.right, right.left))
    
    return True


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
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    
    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()
    
    return result


if __name__ == "__main__":
    # Test case 1: symmetric tree [1,2,2,3,4,4,3]
    root1 = build_tree_from_list([1, 2, 2, 3, 4, 4, 3])
    result1_recursive = is_symmetric_recursive(root1)
    result1_iterative = is_symmetric_iterative(root1)
    list1 = tree_to_list(root1)
    print(f"Tree: {list1}")
    print(f"  Recursive: {result1_recursive}")
    print(f"  Iterative: {result1_iterative}")
    assert result1_recursive == result1_iterative == True
    
    # Test case 2: asymmetric tree [1,2,2,null,3,null,3]
    root2 = build_tree_from_list([1, 2, 2, None, 3, None, 3])
    result2_recursive = is_symmetric_recursive(root2)
    result2_iterative = is_symmetric_iterative(root2)
    list2 = tree_to_list(root2)
    print(f"\nTree: {list2}")
    print(f"  Recursive: {result2_recursive}")
    print(f"  Iterative: {result2_iterative}")
    assert result2_recursive == result2_iterative == False
    
    # Test case 3: single node
    root3 = build_tree_from_list([1])
    result3 = is_symmetric_recursive(root3)
    print(f"\nTree: [1]")
    print(f"  Symmetric: {result3}")
    assert result3 == True
    
    # Test case 4: empty tree
    result4 = is_symmetric_recursive(None)
    print(f"\nEmpty tree: Symmetric: {result4}")
    assert result4 == True
    
    print("\nAll symmetric tree tests passed!")
