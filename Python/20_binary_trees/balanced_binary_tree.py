"""
Binary Tree - Balanced Binary Tree
Problem: Given the root of a binary tree, determine if it is height-balanced.
A height-balanced binary tree is defined as: a binary tree in which the left and right
subtrees of every node differ in height by no more than 1.
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_balanced_optimized(root):
    """
    Check if binary tree is balanced using optimized post-order traversal.
    """
    def check_balance(node):
        if not node:
            return 0
        left_height = check_balance(node.left)
        if left_height == -1:
            return -1
        right_height = check_balance(node.right)
        if right_height == -1:
            return -1
        if abs(left_height - right_height) > 1:
            return -1
        return 1 + max(left_height, right_height)
    
    return check_balance(root) != -1


def is_balanced_naive(root):
    if not root:
        return True
    def get_height(node):
        if not node:
            return 0
        return 1 + max(get_height(node.left), get_height(node.right))
    
    def get_balance_factor(node):
        if not node:
            return 0
        return get_height(node.left) - get_height(node.right)
    
    balance = get_balance_factor(root)
    if abs(balance) > 1:
        return False
    return is_balanced_naive(root.left) and is_balanced_naive(root.right)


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


if __name__ == "__main__":
    root1 = build_tree_from_list([3, 9, 20, None, None, 15, 7])
    print(f"Optimized: {is_balanced_optimized(root1)}")
    print(f"Naive: {is_balanced_naive(root1)}")
    assert is_balanced_optimized(root1) == is_balanced_naive(root1) == True
    root2 = build_tree_from_list([1, 2, 2, 3, 3, None, None, 4, 4])
    print(f"Optimized: {is_balanced_optimized(root2)}")
    print(f"Naive: {is_balanced_naive(root2)}")
    assert is_balanced_optimized(root2) == is_balanced_naive(root2) == False
    assert is_balanced_optimized(None) == is_balanced_naive(None) == True
    single = build_tree_from_list([1])
    assert is_balanced_optimized(single) == is_balanced_naive(single) == True
    print("All tests passed!")