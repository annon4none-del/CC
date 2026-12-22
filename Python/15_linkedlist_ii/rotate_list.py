"""
LinkedList II - Rotate list
Session 15, 2 hours

Problem: Given the head of a linked list, rotate the list to the right by k places.
k is non-negative.

Example 1:
Input: 1 -> 2 -> 3 -> 4 -> 5 -> NULL, k = 2
Output: 4 -> 5 -> 1 -> 2 -> 3 -> NULL

Example 2:
Input: 0 -> 1 -> 2 -> NULL, k = 4
Output: 2 -> 0 -> 1 -> NULL

Algorithm (Optimal):
- Find length and tail, connect tail to head (make it circular)
- Calculate effective k = k % length
- Find new tail at position (length - k - 1), new head at (length - k)
- Break circle at new tail

Time Complexity: O(n), Space: O(1)
"""
def rotate_right_optimal(head, k):
    if head is None or head.next is None or k == 0:
        return head
    # Find length and tail
    length = 1
    tail = head
    while tail.next:
        tail = tail.next
        length += 1
    # Make circular
    tail.next = head
    k = k % length
    if k == 0:
        tail.next = None
        return head
    # Find new tail and new head
    steps = length - k - 1
    new_tail = head
    for _ in range(steps):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head