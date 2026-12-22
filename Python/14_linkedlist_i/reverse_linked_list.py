"""
LinkedList I - Reverse LinkedList
Session 14, 2 hours

Problem: Reverse a singly linked list.
Example:
Input: 1 -> 2 -> 3 -> 4 -> 5
Output: 5 -> 4 -> 3 -> 2 -> 1

Algorithm (Iterative - Three-pointer approach):
- Use three pointers: prev, current, next
- Initialize prev = None, current = head
- While current is not None:
  - Save next node: next = current.next
  - Reverse current's pointer: current.next = prev
  - Move prev and current forward: prev = current, current = next
- Return prev (new head)

Time Complexity: O(n) - visit each node once
Space Complexity: O(1) - three pointers only

Algorithm (Recursive - alternative):
- Base case: if head is None or head.next is None, return head
- Recursively reverse the rest: new_head = reverse_recursive(head.next)
- Put head at the end of reversed rest: head.next.next = head
- Set head.next = None to avoid cycle
- Return new_head

Time Complexity: O(n) - recursion depth
Space Complexity: O(n) - recursion stack (O(1) tail recursion not supported in Python)

Algorithm (Pythonic - using slicing on values):
- Collect values, reverse, rebuild list
- Not in-place, O(n) space, O(n) time
- Useful for understanding but not practical for interviews
"""

def reverse_linked_list_iterative(head):
    """
    Reverse linked list using iterative three-pointer approach.
    
    Args:
        head (ListNode): Head of linked list
        
    Returns:
        ListNode: New head of reversed linked list
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    prev = None
    current = head
    
    while current:
        # Save next node before changing current.next
        next_node = current.next
        
        # Reverse the pointer
        current.next = prev
        
        # Move pointers forward
        prev = current
        current = next_node
    
    return prev  # prev is the new head


def reverse_linked_list_recursive(head):
    """
    Reverse linked list using recursive approach.
    
    Args:
        head (ListNode): Head of linked list
        
    Returns:
        ListNode: New head of reversed linked list
        
    Time Complexity: O(n)
    Space Complexity: O(n) - recursion stack
    """
    # Base case: empty list or single node
    if head is None or head.next is None:
        return head
    
    # Recursively reverse the rest of the list
    new_head = reverse_linked_list_recursive(head.next)
    
    # Put current head at the end of the reversed portion
    # head.next is the last node of the reversed sublist
    head.next.next = head
    head.next = None  # Avoid cycle
    
    return new_head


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


def print_linked_list(head):
    """Print linked list."""
    values = linked_list_to_list(head)
    print(" -> ".join(str(v) for v in values) + " -> None" if values else "Empty list")


if __name__ == "__main__":
    print("=== Testing reverse_linked_list_iterative ===")
    
    # Create list: 1 -> 2 -> 3 -> 4 -> 5
    head = create_linked_list([1, 2, 3, 4, 5])
    print("Original: ", end="")
    print_linked_list(head)
    
    reversed_head = reverse_linked_list_iterative(head)
    print("Reversed: ", end="")
    print_linked_list(reversed_head)
    assert linked_list_to_list(reversed_head) == [5, 4, 3, 2, 1]
    
    # Test with 2 elements
    head = create_linked_list([1, 2])
    reversed_head = reverse_linked_list_iterative(head)
    print("Two elements reversed: ", end="")
    print_linked_list(reversed_head)
    assert linked_list_to_list(reversed_head) == [2, 1]
    
    # Test with single element
    head = create_linked_list([1])
    reversed_head = reverse_linked_list_iterative(head)
    print("Single element reversed: ", end="")
    print_linked_list(reversed_head)
    assert linked_list_to_list(reversed_head) == [1]
    
    # Test with empty list
    head = create_linked_list([])
    reversed_head = reverse_linked_list_iterative(head)
    print("Empty list reversed: ", end="")
    print_linked_list(reversed_head)
    assert reversed_head is None
    
    print("\n=== Testing reverse_linked_list_recursive ===")
    
    # Create list: 1 -> 2 -> 3
    head = create_linked_list([1, 2, 3])
    print("Original: ", end="")
    print_linked_list(head)
    
    reversed_head = reverse_linked_list_recursive(head)
    print("Reversed: ", end="")
    print_linked_list(reversed_head)
    assert linked_list_to_list(reversed_head) == [3, 2, 1]
    
    # Test base cases
    head = create_linked_list([1])
    reversed_head = reverse_linked_list_recursive(head)
    print("Single element reversed: ", end="")
    print_linked_list(reversed_head)
    assert linked_list_to_list(reversed_head) == [1]
    
    head = create_linked_list([])
    reversed_head = reverse_linked_list_recursive(head)
    print("Empty list reversed: ", end="")
    print_linked_list(reversed_head)
    assert reversed_head is None
    
    print("\nAll reverse linked list tests passed!")
