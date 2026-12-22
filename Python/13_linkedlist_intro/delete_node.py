"""
LinkedList Introduction - Delete Node from given position
Session 13, 2 hours

Problem: Delete a node at a given position in a linked list.
Position is 0-indexed. Position 0 means deleting the head node.

Algorithm (Iterative):
- If position is 0: return head.next (new head)
- Otherwise, traverse to the node just before the target position
- Bypass the target node: current.next = current.next.next
- Handle edge case: position beyond list length

Time Complexity: O(n) - may need to traverse to position
Space Complexity: O(1) - no extra space

Algorithm (Recursive - alternative):
- Base case: if position == 0, return head.next (delete head)
- Recursive case: head.next = delete_recursive(head.next, position-1)
- Return head

Key Insight:
- Must handle: empty list, position 0, position beyond list length
- Need to maintain the links correctly when bypassing the node
- For singly-linked list, we need the previous node to delete the current node
"""

def delete_node_iterative(head, position):
    """
    Delete node at given position using iterative approach.
    
    Args:
        head (ListNode): Head of linked list
        position (int): Position to delete (0-indexed)
        
    Returns:
        ListNode: New head of linked list
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    # Edge case: empty list
    if head is None:
        return None
    
    # Case: delete head (position 0)
    if position == 0:
        return head.next  # New head is the next node
    
    # Traverse to the node just before the target position
    current = head
    for i in range(position - 1):
        current = current.next
        # If we reach None, position is beyond list length
        if current is None:
            return head  # Position beyond list, nothing to delete
    
    # Check if there's a node to delete after current
    if current.next is None:
        return head  # Position beyond list, nothing to delete
    
    # Bypass the target node
    current.next = current.next.next
    
    return head


def delete_node_recursive(head, position):
    """
    Delete node at given position using recursive approach.
    
    Args:
        head (ListNode): Head of linked list
        position (int): Position to delete (0-indexed)
        
    Returns:
        ListNode: New head of linked list
        
    Time Complexity: O(n) - recursion depth
    Space Complexity: O(n) - recursion stack
    """
    # Base case: empty list
    if head is None:
        return None
    
    # Case: delete head
    if position == 0:
        return head.next
    
    # Recursive case: delete from next node
    head.next = delete_node_recursive(head.next, position - 1)
    return head


def create_linked_list(values):
    """Create linked list from values (helper function)."""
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
    print("=== Testing delete_node_iterative ===")
    
    # Create list: 1 -> 2 -> 3 -> 4 -> 5
    head = create_linked_list([1, 2, 3, 4, 5])
    print("Original: ", end="")
    # Can't print directly, convert to list
    print(linked_list_to_list(head))
    
    # Delete at position 0 (head)
    head = delete_node_iterative(head, 0)
    print("After del(0): ", end="")
    print(linked_list_to_list(head))
    assert linked_list_to_list(head) == [2, 3, 4, 5]
    
    # Delete at position 2 (node with value 4)
    head = delete_node_iterative(head, 2)
    print("After del(2): ", end="")
    print(linked_list_to_list(head))
    assert linked_list_to_list(head) == [2, 3, 5]
    
    # Delete at last position
    head = delete_node_iterative(head, 2)
    print("After del(2): ", end="")
    print(linked_list_to_list(head))
    assert linked_list_to_list(head) == [2, 3]
    
    # Test recursive
    print("\n=== Testing delete_node_recursive ===")
    head = create_linked_list([1, 2, 3, 4, 5])
    print("Original:", linked_list_to_list(head))
    
    head = delete_node_recursive(head, 2)
    print("After del_rec(2):", linked_list_to_list(head))
    assert linked_list_to_list(head) == [1, 2, 4, 5]
    
    print("\nAll delete_node tests passed!")
