"""
LinkedList II - Remove duplicates from sorted list
Session 15, 2 hours

Problem: Given the head of a sorted linked list, delete all duplicates such that each 
element appears only once. Return the linked list sorted as well.

Example 1:
Input: 1 -> 1 -> 2
Output: 1 -> 2

Example 2:
Input: 1 -> 1 -> 2 -> 3 -> 3
Output: 1 -> 2 -> 3

Algorithm (Iterative):
- Use a current pointer starting at head
- While current and current.next exist:
  - If current.val == current.next.val: skip the duplicate (current.next = current.next.next)
  - Else: move current forward (current = current.next)
- Return head

Time Complexity: O(n) - single pass through list
Space Complexity: O(1) - in-place, only current pointer

Algorithm (Recursive - alternative):
- Base case: if head is None or head.next is None, return head
- If head.val == head.next.val: skip duplicate, recurse on head.next
- Else: head.next = remove_recursive(head.next), return head

Key Insight:
- Since list is sorted, duplicates are adjacent
- Only need to compare current node with next node
- Must be careful not to lose the rest of the list when skipping
"""

def delete_duplicates_iterative(head):
    """
    Remove duplicates from sorted linked list iteratively.
    
    Args:
        head (ListNode): Head of sorted linked list
        
    Returns:
        ListNode: Head of list with duplicates removed
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    current = head
    
    while current and current.next:
        if current.val == current.next.val:
            # Skip the duplicate node
            current.next = current.next.next
        else:
            # Move to next node (only if no deletion happened)
            current = current.next
    
    return head


def delete_duplicates_recursive(head):
    """
    Remove duplicates from sorted linked list recursively.
    
    Args:
        head (ListNode): Current node being examined
        
    Returns:
        ListNode: Head of list with duplicates removed
        
    Time Complexity: O(n) - recursion depth
    Space Complexity: O(n) - recursion stack
    """
    # Base case: empty list or last node
    if head is None or head.next is None:
        return head
    
    # If current node has same value as next, skip next
    if head.val == head.next.val:
        head.next = head.next.next
        # Recursively process (might have more duplicates)
        return delete_duplicates_recursive(head)
    else:
        # No duplicate, move to next
        head.next = delete_duplicates_recursive(head.next)
        return head


def create_list_from_ints(int_list):
    """Helper to create linked list from Python list."""
    if not int_list:
        return None
    head = ListNode(int_list[0])
    current = head
    for val in int_list[1:]:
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
    """Print linked list values."""
    values = linked_list_to_list(head)
    print(" -> ".join(str(v) for v in values) + " -> None" if values else "Empty list")


if __name__ == "__main__":
    print("=== Testing delete_duplicates_iterative ===")
    
    # Example 1: 1 -> 1 -> 2
    head = create_list_from_ints([1, 1, 2])
    print("Original: ", end="")
    print_linked_list(head)
    
    result = delete_duplicates_iterative(head)
    print("After dedup: ", end="")
    print_linked_list(result)
    assert linked_list_to_list(result) == [1, 2]
    
    # Example 2: 1 -> 1 -> 2 -> 3 -> 3
    head = create_list_from_ints([1, 1, 2, 3, 3])
    print("\nOriginal: ", end="")
    print_linked_list(head)
    
    result = delete_duplicates_iterative(head)
    print("After dedup: ", end="")
    print_linked_list(result)
    assert linked_list_to_list(result) == [1, 2, 3]
    
    # Test with no duplicates
    head = create_list_from_ints([1, 2, 3, 4])
    result = delete_duplicates_iterative(head)
    print("\nNo duplicates: ", end="")
    print_linked_list(result)
    assert linked_list_to_list(result) == [1, 2, 3, 4]
    
    # Test with all duplicates
    head = create_list_from_ints([1, 1, 1, 1])
    result = delete_duplicates_iterative(head)
    print("\nAll duplicates: ", end="")
    print_linked_list(result)
    assert linked_list_to_list(result) == [1]
    
    print("\n=== Testing delete_duplicates_recursive ===")
    
    # Example 1
    head = create_list_from_ints([1, 1, 2])
    result = delete_duplicates_recursive(head)
    print(f"Recursive example 1: {linked_list_to_list(result)} (expected: [1, 2])")
    assert linked_list_to_list(result) == [1, 2]
    
    # Example 2
    head = create_list_from_ints([1, 1, 2, 3, 3])
    result = delete_duplicates_recursive(head)
    print(f"Recursive example 2: {linked_list_to_list(result)} (expected: [1, 2, 3])")
    assert linked_list_to_list(result) == [1, 2, 3]
    
    print("\nAll remove duplicates tests passed!")
