"""
LinkedList Introduction - Search Node in a linked list
Session 13, 2 hours

Problem: Search for a given value in a linked list and return its position (index).
Return -1 if the value is not found.

Algorithm (Iterative):
- Start from head, traverse the linked list
- Keep track of current index
- If node value matches, return current index
- If reaching end (None), return -1

Time Complexity: O(n) - may need to traverse entire list
Space Complexity: O(1) - no extra space

Algorithm (Recursive - alternative):
- Base case: if head is None, return -1 (not found)
- If head.val == target, return 0
- Recursive result from head.next: if found at index i, return i+1
- If not found, return -1

Time Complexity: O(n) - recursion depth
Space Complexity: O(n) - recursion stack
"""

def search_node_iterative(head, target):
    """
    Search for target value in linked list iteratively.
    
    Args:
        head (ListNode): Head of linked list
        target: Value to search for
        
    Returns:
        int: Index of first occurrence, or -1 if not found
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    current = head
    index = 0
    
    while current:
        if current.val == target:
            return index
        current = current.next
        index += 1
    
    return -1


def search_node_recursive(head, target):
    """
    Search for target value in linked list recursively.
    
    Args:
        head (ListNode): Current node being examined
        target: Value to search for
        
    Returns:
        int: Index of first occurrence relative to current node, or -1 if not found
        
    Time Complexity: O(n)
    Space Complexity: O(n) - recursion stack
    """
    # Base case: reached end of list
    if head is None:
        return -1
    
    # If current node has the target
    if head.val == target:
        return 0
    
    # Search in remaining list
    index = search_node_recursive(head.next, target)
    
    # If found in remaining list, adjust index
    if index >= 0:
        return index + 1
    else:
        return -1


def create_linked_list(values):
    """Create linked list from values."""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """Convert linked list to Python list."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


if __name__ == "__main__":
    print("=== Testing search_node_iterative ===")
    
    # Create list: 1 -> 2 -> 3 -> 4 -> 5
    head = create_linked_list([1, 2, 3, 4, 5])
    
    # Test cases
    tests = [
        (head, 3, 2),   # Found at index 2
        (head, 1, 0),   # Found at head
        (head, 5, 4),   # Found at tail
        (head, 6, -1),  # Not found
        (head, 100, -1), # Not found
    ]
    
    for head, target, expected in tests:
        result = search_node_iterative(head, target)
        print(f"search_iterative(head, {target}) = {result} (expected: {expected})")
        assert result == expected, f"Mismatch for target {target}"
    
    print("\n=== Testing search_node_recursive ===")
    head = create_linked_list([1, 2, 3, 4, 5])
    
    for head, target, expected in tests:
        result = search_node_recursive(head, target)
        print(f"search_recursive(head, {target}) = {result} (expected: {expected})")
        assert result == expected, f"Mismatch for target {target}"
    
    print("\nAll search_node tests passed!")
