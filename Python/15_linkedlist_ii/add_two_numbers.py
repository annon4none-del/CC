"""
LinkedList II - Add two numbers
Session 15, 2 hours

Problem: You are given two non-empty linked lists representing two non-negative integers.
The digits are stored in reverse order, and each node contains a single digit.
Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not have any leading zero integer, except the number 0 itself.
Example:
Input: l1 = [2, 4, 3], l2 = [5, 6, 4]
Output: [7, 0, 8]
Explanation: 342 + 465 = 807.

Algorithm (Iterative - digit by digit addition):
- Initialize dummy head and current pointer
- Initialize carry = 0
- While l1 is not None or l2 is not None or carry > 0:
  - Get digit from l1 (0 if l1 is None): d1 = l1.val if l1 else 0
  - Get digit from l2 (0 if l2 is None): d2 = l2.val if l2 else 0
  - Calculate sum: total = d1 + d2 + carry
  - Calculate new digit: digit = total % 10
  - Update carry: carry = total // 10
  - Create new node with digit, append to result
  - Move l1 and l2 forward if not None
- Return the head (dummy.next)

Time Complexity: O(max(n, m)) - where n and m are lengths of the two lists
Space Complexity: O(max(n, m)) - for the result list (or O(1) if output doesn't count)

Algorithm (Recursive - alternative):
- Similar digit-by-digit addition using recursion
- More complex due to carry propagation
- Not recommended for this problem

Key Insight:
- Process digits from least significant to most significant (since lists are reversed)
- Handle carry at each step
- Continue even after both lists are exhausted if there's a carry
- The result list may have one more node than the longer input list
"""

def add_two_numbers(l1, l2):
    """
    Add two numbers represented by linked lists (digits in reverse order).
    
    Args:
        l1 (ListNode): Head of first number (least significant digit first)
        l2 (ListNode): Head of second number (least significant digit first)
        
    Returns:
        ListNode: Head of result linked list (sum, least significant digit first)
        
    Time Complexity: O(max(n, m))
    Space Complexity: O(max(n, m)) - for result list
    
    Example:
        >>> l1 = create_list_from_ints([2, 4, 3])  # represents 342
        >>> l2 = create_list_from_ints([5, 6, 4])  # represents 465
        >>> result = add_two_numbers(l1, l2)
        >>> linked_list_to_list(result)  # represents 807 -> [7, 0, 8]
        [7, 0, 8]
    """
    dummy_head = ListNode(0)
    current = dummy_head
    carry = 0
    
    while l1 or l2 or carry:
        # Get current digits (0 if list is exhausted)
        d1 = l1.val if l1 else 0
        d2 = l2.val if l2 else 0
        
        # Calculate sum and carry
        total = d1 + d2 + carry
        digit = total % 10
        carry = total // 10
        
        # Create new node and link it
        current.next = ListNode(digit)
        current = current.next
        
        # Move to next nodes if available
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next
    
    return dummy_head.next


def create_list_from_ints(int_list):
    """Helper to create linked list from Python list of integers."""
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


if __name__ == "__main__":
    print("=== Testing add_two_numbers ===")
    
    # Example from problem: 342 + 465 = 807
    l1 = create_list_from_ints([2, 4, 3])  # 342
    l2 = create_list_from_ints([5, 6, 4])  # 465
    
    result = add_two_numbers(l1, l2)
    result_list = linked_list_to_list(result)
    print(f"l1: [2,4,3] (number 342), l2: [5,6,4] (number 465)")
    print(f"Result: {result_list} (expected: [7, 0, 8], number 807)")
    assert result_list == [7, 0, 8], f"Mismatch: got {result_list}"
    
    # Test: 0 + 0 = 0
    l1 = create_list_from_ints([0])
    l2 = create_list_from_ints([0])
    result = add_two_numbers(l1, l2)
    result_list = linked_list_to_list(result)
    print(f"0 + 0: {result_list} (expected: [0])")
    assert result_list == [0]
    
    # Test: 999 + 1 = 1000
    l1 = create_list_from_ints([9, 9, 9])  # 999
    l2 = create_list_from_ints([1])  # 1
    result = add_two_numbers(l1, l2)
    result_list = linked_list_to_list(result)
    print(f"999 + 1: {result_list} (expected: [0, 0, 0, 1], number 1000)")
    assert result_list == [0, 0, 0, 1], f"Mismatch: got {result_list}"
    
    # Test: different lengths
    l1 = create_list_from_ints([1, 8])  # 81
    l2 = create_list_from_ints([0])  # 0
    result = add_two_numbers(l1, l2)
    result_list = linked_list_to_list(result)
    print(f"81 + 0: {result_list} (expected: [1, 8])")
    assert result_list == [1, 8]
    
    print("\nAll add_two_numbers tests passed!")
