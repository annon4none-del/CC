"""
LinkedList I - Merge Two sorted LinkedList
Session 14, 2 hours

Problem: Merge two sorted linked lists into one sorted linked list and return it.
The list should be made by splicing together the nodes of the first two lists.

Algorithm (Iterative - Dummy Node approach):
- Create a dummy node to simplify edge cases
- Use a tail pointer that always points to the last node of the merged list
- Compare values from both lists, append the smaller one to tail
- Move the pointer in the list from which we took the node
- When one list is exhausted, append the remaining of the other list
- Return dummy.next (the head of merged list)

Time Complexity: O(n + m) - visit each node once
Space Complexity: O(1) - only dummy and tail pointers (not counting output)

Algorithm (Recursive - alternative):
- Base case: if either list is None, return the other
- Compare heads, set smaller head's next to merged result of rest
- Return the smaller head

Time Complexity: O(n + m) - visit each node once
Space Complexity: O(n + m) - recursion stack depth
"""

def merge_two_sorted_iterative(l1, l2):
    """
    Merge two sorted linked lists iteratively.
    
    Args:
        l1 (ListNode): Head of first sorted linked list
        l2 (ListNode): Head of second sorted linked list
        
    Returns:
        ListNode: Head of merged sorted linked list
        
    Time Complexity: O(n + m)
    Space Complexity: O(1)
    """
    # Create dummy node to simplify edge cases
    dummy = ListNode()
    tail = dummy
    
    # Traverse both lists
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    
    # Append remaining nodes from either list
    tail.next = l1 if l1 else l2
    
    return dummy.next  # Head of merged list (skip dummy)


def merge_two_sorted_recursive(l1, l2):
    """
    Merge two sorted linked lists recursively.
    
    Args:
        l1 (ListNode): Head of first sorted linked list
        l2 (ListNode): Head of second sorted linked list
        
    Returns:
        ListNode: Head of merged sorted linked list
        
    Time Complexity: O(n + m)
    Space Complexity: O(n + m) - recursion stack
    """
    # Base case: if either list is empty, return the other
    if l1 is None:
        return l2
    if l2 is None:
        return l1
    
    # Ensure l1 has smaller value
    if l1.val <= l2.val:
        l1.next = merge_two_sorted_recursive(l1.next, l2)
        return l1
    else:
        l2.next = merge_two_sorted_recursive(l1, l2.next)
        return l2


def create_linked_list(values):
    """Create linked list from Python list."""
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
    """Print linked list values."""
    values = linked_list_to_list(head)
    print(" -> ".join(str(v) for v in values) + " -> None" if values else "Empty list")


if __name__ == "__main__":
    print("=== Testing merge_two_sorted_iterative ===")
    
    # Create two sorted lists: 1->2->4 and 1->3->4
    l1 = create_linked_list([1, 2, 4])
    l2 = create_linked_list([1, 3, 4])
    
    print("List 1: ", end="")
    print_linked_list(l1)
    print("List 2: ", end="")
    print_linked_list(l2)
    
    merged = merge_two_sorted_iterative(l1, l2)
    print("Merged: ", end="")
    print_linked_list(merged)
    assert linked_list_to_list(merged) == [1, 1, 2, 3, 4, 4]
    
    # Test with one empty list
    l1 = create_linked_list([1, 2, 3])
    l2 = create_linked_list([])
    merged = merge_two_sorted_iterative(l1, l2)
    print("Merge with empty list 2: ", end="")
    print_linked_list(merged)
    assert linked_list_to_list(merged) == [1, 2, 3]
    
    # Test with both empty
    merged = merge_two_sorted_iterative(create_linked_list([]), create_linked_list([]))
    print("Merge both empty: ", end="")
    print_linked_list(merged)
    assert linked_list_to_list(merged) == []
    
    print("\n=== Testing merge_two_sorted_recursive ===")
    
    # Create two sorted lists: 1->2->4 and 1->3->4
    l1 = create_linked_list([1, 2, 4])
    l2 = create_linked_list([1, 3, 4])
    
    merged = merge_two_sorted_recursive(l1, l2)
    print("Merged (recursive): ", end="")
    print_linked_list(merged)
    assert linked_list_to_list(merged) == [1, 1, 2, 3, 4, 4]
    
    print("\nAll merge two sorted tests passed!")
