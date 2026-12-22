"""
LinkedList I - Find mid of the LinkedList
Session 14, 2 hours

Problem: Find the middle node of a singly linked list.
If there are two middle nodes (even number of nodes), return the second middle node.

Algorithm (Two-pointer / Slow-Fast pointer):
- Use two pointers: slow and fast
- Initialize both at head
- Move slow pointer by 1 step, fast pointer by 2 steps
- When fast pointer reaches the end, slow pointer will be at the middle

Key Insight:
- When fast pointer moves 2 steps and slow moves 1 step, when fast reaches end,
  slow is guaranteed to be at the middle position
- For even number of nodes (e.g., 4 nodes: 1->2->3->4), slow will point to node 3
  (the second middle node), which is the standard convention
- For odd number of nodes (e.g., 5 nodes: 1->2->3->4->5), slow will point to node 3
  (the exact middle node)

Time Complexity: O(n) - single pass through list
Space Complexity: O(1) - two pointers only
"""

def find_middle_iterative(head):
    """
    Find middle node using slow-fast pointer approach.
    
    Args:
        head (ListNode): Head of linked list
        
    Returns:
        ListNode: Middle node (or second middle if even number of nodes)
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if head is None:
        return None
    
    slow = head
    fast = head
    
    # Move fast by 2 steps and slow by 1 step
    # Continue while fast can move 2 steps ahead
    while fast and fast.next:
        slow = slow.next      # Move slow by 1
        fast = fast.next.next  # Move fast by 2
    
    # slow is now at the middle node
    return slow


def find_middle_recursive(head):
    """
    Find middle node using recursive approach (less efficient).
    
    Args:
        head (ListNode): Current node
        count (int): Current position/count
        
    Returns:
        ListNode: Middle node
        
    Time Complexity: O(n) - recursion depth
    Space Complexity: O(n) - recursion stack
    """
    # Helper function with count tracking
    def _find_middle(node, count):
        if node is None:
            return None, count
        
        # Recurse to next node first
        result, remaining = _find_middle(node.next, count + 1)
        
        # When we come back, count represents nodes remaining
        # Middle is when remaining <= 1 (for odd) or remaining == 1 (for even convention)
        if remaining <= 1:
            return node, remaining - 1
        else:
            return result, remaining - 1
    
    result, _ = _find_middle(head, 0)
    return result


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
    print("=== Testing find_middle_iterative ===")
    
    # Test 1: Odd number of nodes (5)
    head = create_linked_list([1, 2, 3, 4, 5])
    middle = find_middle_iterative(head)
    print(f"Odd (5 nodes): middle = {middle.val} (expected: 3)")
    assert middle.val == 3
    
    # Test 2: Even number of nodes (4)
    head = create_linked_list([1, 2, 3, 4])
    middle = find_middle_iterative(head)
    print(f"Even (4 nodes): middle = {middle.val} (expected: 3, second middle)")
    assert middle.val == 3  # Second middle node
    
    # Test 3: Single node
    head = create_linked_list([1])
    middle = find_middle_iterative(head)
    print(f"Single node: middle = {middle.val} (expected: 1)")
    assert middle.val == 1
    
    # Test 4: Two nodes
    head = create_linked_list([1, 2])
    middle = find_middle_iterative(head)
    print(f"Two nodes: middle = {middle.val} (expected: 2, second middle)")
    assert middle.val == 2  # Second middle
    
    # Test 5: Empty list
    head = create_linked_list([])
    middle = find_middle_iterative(head)
    print(f"Empty list: middle = {middle} (expected: None)")
    assert middle is None
    
    print("\n=== Testing find_middle_recursive ===")
    
    # Test odd
    head = create_linked_list([1, 2, 3, 4, 5])
    middle = find_middle_recursive(head)
    print(f"Odd (5 nodes): middle = {middle.val if middle else None} (expected: 3)")
    assert middle and middle.val == 3
    
    # Test even
    head = create_linked_list([1, 2, 3, 4])
    middle = find_middle_recursive(head)
    print(f"Even (4 nodes): middle = {middle.val if middle else None} (expected: 3)")
    assert middle and middle.val == 3
    
    print("\nAll find middle tests passed!")
