"""
Stack I - Smaller element on left
Session 17, 2 hours

Problem: Given an array arr, for each element find the first smaller element on the left side.
More formally, for each arr[i], find the largest j < i such that arr[j] < arr[i].
If no such element exists, return -1 for that position.

Example:
Input: arr = [1, 3, 2, 4]
Output: [-1, 1, 1, 2]
Explanation:
- For arr[0]=1: no element on left, so -1
- For arr[1]=3: arr[0]=1 < 3, so 1
- For arr[2]=2: arr[0]=1 < 2, so 1 (arr[1]=3 is not < 2)
- For arr[3]=4: arr[2]=2 < 4, so 2

Algorithm (Using Stack - O(n) approach):
- Use a stack to maintain elements in increasing order
- Iterate through the array
- For each element, pop from stack while stack top >= current element
- After popping, if stack is empty: answer is -1
- Else: answer is stack top
- Push current element onto stack

Time Complexity: O(n) - each element pushed and popped at most once
Space Complexity: O(n) - for the stack

Algorithm (Brute Force - O(n^2)):
- For each element, look at all elements on the left
- Time Complexity: O(n^2), Space: O(1) extra

Key Insight:
- The stack maintains a monotonic increasing sequence
- When we encounter a new element, we need to find the first smaller element to its left
- By popping elements >= current, we reveal the first smaller element
- This is similar to the "Next Smaller Element" problem but looking left instead of right
"""

def smaller_element_left(arr):
    """
    Find the first smaller element on the left for each array element.
    
    Args:
        arr (list): Input array
        
    Returns:
        list: For each element, the first smaller element on the left, or -1 if none
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for stack
    """
    n = len(arr)
    if n == 0:
        return []
    
    result = [-1] * n  # Default -1 when no smaller element exists
    stack = []  # Will store indices of elements in increasing order
    
    for i in range(n):
        # Pop elements from stack that are >= current element
        # We want the first element that is strictly smaller
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        
        # After popping, if stack is not empty, top is the first smaller element
        if stack:
            result[i] = arr[stack[-1]]
        # Else result[i] remains -1 (no smaller element on left)
        
        # Push current index onto stack
        stack.append(i)
    
    return result


def smaller_element_left_brute(arr):
    """
    Find first smaller element on left using brute force O(n^2).
    
    Args:
        arr (list): Input array
        
    Returns:
        list: Same as above but O(n^2) time
    """
    n = len(arr)
    result = [-1] * n
    
    for i in range(n):
        # Look at all elements to the left
        for j in range(i - 1, -1, -1):
            if arr[j] < arr[i]:
                result[i] = arr[j]
                break  # Found the first (rightmost) smaller element
    
    return result


if __name__ == "__main__":
    test_arrays = [
        [1, 3, 2, 4],
        [4, 3, 2, 1],
        [1, 2, 3, 4],
        [2, 1, 3],
        [1],
        [],
    ]
    
    for arr in test_arrays:
        optimal = smaller_element_left(arr)
        brute = smaller_element_left_brute(arr) if arr else []
        
        print(f"Array: {arr}")
        print(f"  Optimal (stack): {optimal}")
        if brute:
            print(f"  Brute force: {brute}")
        assert optimal == brute if arr else optimal == [], f"Mismatch for {arr}"
    
    print("\nAll smaller element on left tests passed!")
