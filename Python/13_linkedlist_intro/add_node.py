"""
LinkedList Introduction - Add Node on any position
Session 13, 2 hours

Problem: Implement a linked list and add a new node at a given position.
Position is 0-indexed. Position 0 means inserting at the head.

Algorithm (Iterative):
- Create new node with given data
- If position is 0: new node becomes the head, old head becomes next
- Otherwise, traverse to the node just before the desired position
- Insert new node by adjusting pointers:
  - new_node.next = current.next
  - current.next = new_node

Time Complexity: O(n) - may need to traverse to position
Space Complexity: O(1) - only new node allocation

Algorithm (Recursive - alternative):
- Base case: if position == 0, insert new node
- Recursive case: move to next node, position-1
- Return head to maintain the link

Key Insight:
- Must handle edge case: position >= length of list (should append at end or error)
- Must handle empty list case
- Pointer manipulation is critical: save references before modifying
"""

class ListNode:
    """Node for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def add_node_iterative(head, data, position):
    """
    Add new node at given position using iterative approach.
    
    Args:
        head (ListNode): Head of linked list (None if empty)
        data: Value for new node
        position (int): Position to insert at (0-indexed)
        
    Returns:
        ListNode: New head of linked list
        
    Time Complexity: O(n) - may traverse to position
    Space Complexity: O(1) - only new node
    """
    # Create the new node
    new_node = ListNode(data)
    
    # Edge case: position 0 - insert at head
    if position == 0:
        new_node.next = head
        return new_node
    
    # Traverse to the node before the insertion point
    current = head
    for i in range(position - 1):
        # If we reach the end before the position, append at the end
        if current is None:
            # Position exceeds list length, append at end
            # Find the last node and attach
            if head is None:
                return new_node  # Empty list
            last = head
            while last.next:
                last = last.next
            last.next = new_node
            return head
        current = current.next
    
    # Insert after current node
    if current is None:
        # Position beyond list length, should not happen after above handling
        return head
    
    new_node.next = current.next
    current.next = new_node
    
    return head


def add_node_recursive(head, data, position):
    """
    Add new node at given position using recursive approach.
    
    Args:
        head (ListNode): Head of linked list (None if empty)
        data: Value for new node
        position (int): Position to insert at (0-indexed)
        
    Returns:
        ListNode: New head of linked list
        
    Time Complexity: O(n) - recursion depth
    Space Complexity: O(n) - recursion stack
    """
    # Base case: insert at head
    if position == 0:
        new_node = ListNode(data)
        new_node.next = head
        return new_node
    
    # If we reached the end of list without reaching position
    if head is None:
        # List is too short, can't insert at specified position
        # Return original head (or could append at end)
        return head
    
    # Recursive case: move to next node
    head.next = add_node_recursive(head.next, data, position - 1)
    return head


def create_linked_list(values):
    """
    Create a linked list from a list of values.
    
    Args:
        values (list): List of values
        
    Returns:
        ListNode: Head of created linked list
    """
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """
    Convert linked list to Python list for easy printing.
    
    Args:
        head (ListNode): Head of linked list
        
    Returns:
        list: Array representation of linked list
    """
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def print_linked_list(head):
    """Print linked list values."""
    values = linked_list_to_list(head)
    print(" -> ".join(str(v) for v in values) + " -> None" if values else "Empty list")


if __name__ == "__main__":
    # Test iterative approach
    print("=== Testing add_node_iterative ===")
    
    # Create list: 1 -> 2 -> 3
    head = create_linked_list([1, 2, 3])
    print("Original: ", end="")
    print_linked_list(head)
    
    # Add at position 0 (head)
    head = add_node_iterative(head, 0, 0)
    print("After add(0, 0): ", end="")
    print_linked_list(head)
    assert linked_list_to_list(head) == [0, 1, 2, 3]
    
    # Add at position 2 (between 1 and 2)
    head = add_node_iterative(head, 99, 2)
    print("After add(99, 2): ", end="")
    print_linked_list(head)
    assert linked_list_to_list(head) == [0, 1, 99, 2, 3]
    
    # Add at position 5 (beyond length, should append at end)
    head = add_node_iterative(head, 100, 5)
    print("After add(100, 5): ", end="")
    print_linked_list(head)
    assert linked_list_to_list(head) == [0, 1, 99, 2, 3, 100]
    
    # Test recursive approach
    print("\n=== Testing add_node_recursive ===")
    head = create_linked_list([1, 2, 3])
    print("Original: ", end="")
    print_linked_list(head)
    
    head = add_node_recursive(head, 5, 1)
    print("After add(5, 1): ", end="")
    print_linked_list(head)
    assert linked_list_to_list(head) == [1, 5, 2, 3]
    
    print("\nAll add_node tests passed!")
