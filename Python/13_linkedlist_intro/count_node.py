"""
LinkedList Introduction - Count Node in linked list
Session 13, 2 hours

Problem: Count the total number of nodes in a linked list.

Algorithm (Iterative):
- Start from head, traverse the linked list
- Maintain a counter, increment for each node
- Return counter when reaching end (None)

Time Complexity: O(n) - visit each node once
Space Complexity: O(1) - only counter variable

Algorithm (Recursive - alternative):
- Base case: if head is None, return 0
- Recursive case: 1 + count_nodes(head.next)
- Return total count

Time Complexity: O(n) - recursion depth
Space Complexity: O(n) - recursion stack
"""

def count_nodes_iterative(head):
    """
    Count nodes in linked list iteratively.
    
    Args:
        head (ListNode): Head of linked list
        
    Returns:
        int: Total number of nodes
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    count = 0
    current = head
    
    while current:
        count += 1
        current = current.next
    
    return count


def count_nodes_recursive(head):
    """
    Count nodes in linked list recursively.
    
    Args:
        head (ListNode): Current node being counted
        
    Returns:
        int: Total number of nodes from current position
        
    Time Complexity: O(n)
    Space Complexity: O(n) - recursion stack
    """
    # Base case: end of list
    if head is None:
        return 0
    
    # Recursive case: 1 (current node) + rest of list
    return 1 + count_nodes_recursive(head.next)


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
    print("=== Testing count_nodes_iterative ===")
    head = create_linked_list([1, 2, 3, 4, 5])
    result = count_nodes_iterative(head)
    print(f"count_iterative: {result} (expected: 5)")
    assert result == 5
    
    # Empty list
    head = create_linked_list([])
    result = count_nodes_iterative(head)
    print(f"count_iterative (empty): {result} (expected: 0)")
    assert result == 0
    
    # Single node
    head = create_linked_list([1])
    result = count_nodes_iterative(head)
    print(f"count_iterative (single): {result} (expected: 1)")
    assert result == 1
    
    print("\n=== Testing count_nodes_recursive ===")
    head = create_linked_list([1, 2, 3, 4, 5])
    result = count_nodes_recursive(head)
    print(f"count_recursive: {result} (expected: 5)")
    assert result == 5
    
    head = create_linked_list([])
    result = count_nodes_recursive(head)
    print(f"count_recursive (empty): {result} (expected: 0)")
    assert result == 0
    
    head = create_linked_list([1])
    result = count_nodes_recursive(head)
    print(f"count_recursive (single): {result} (expected: 1)")
    assert result == 1
    
    print("\nAll count_node tests passed!")
