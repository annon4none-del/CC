"""
Array I - Maximum subarray sum (Kadane's Algorithm)
Session 4, 2 hours

Problem: Find the contiguous subarray within an array (containing at least one number)
which has the largest sum.

Kadane's Algorithm:
- Initialize max_so_far to negative infinity and current_max to 0
- For each element in the array:
  - current_max = current_max + array[i]
  - If max_so_far < current_max, then max_so_far = current_max
  - If current_max < 0, then current_max = 0

Algorithm Variants:
1. Standard Kadane's: returns maximum sum only
2. Modified: returns both maximum sum and the subarray indices
3. Circular Kadane's: for circular arrays (max of normal and total - min subarray)

Key Insight: If current_max becomes negative, starting a new subarray from the
next element is better than extending the current subarray.

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - constant extra space
"""

def max_subarray_kadane(arr):
    """
    Find maximum subarray sum using Kadane's algorithm.
    
    Args:
        arr (list): List of integers (can contain negative numbers)
        
    Returns:
        int: Maximum subarray sum
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> max_subarray_kadane([-2,1,-3,4,-1,2,1,-5,4])
        6  # subarray [4,-1,2,1] has maximum sum = 6
    """
    if not arr:
        return 0
    
    # Initialize with first element to handle all-negative arrays
    max_so_far = current_max = arr[0]
    
    for num in arr[1:]:
        # Extend current subarray or start new one from current element
        current_max = max(num, current_max + num)
        # Update maximum found so far
        max_so_far = max(max_so_far, current_max)
    
    return max_so_far


def max_subarray_with_indices(arr):
    """
    Find maximum subarray sum and return the sum with indices.
    
    Args:
        arr (list): List of integers
        
    Returns:
        tuple: (max_sum, start_index, end_index) where subarray is arr[start:end+1]
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not arr:
        return 0, -1, -1
    
    max_so_far = current_max = arr[0]
    start = end = 0  # Track best subarray indices
    temp_start = 0   # Track current subarray start
    
    for i in range(1, len(arr)):
        num = arr[i]
        
        # If current_max + num is worse than starting fresh from num
        if num > current_max + num:
            current_max = num
            temp_start = i  # Start new subarray
        else:
            current_max = current_max + num
        
        # Update maximum found so far
        if current_max > max_so_far:
            max_so_far = current_max
            start = temp_start
            end = i
    
    return max_so_far, start, end


def max_circular_subarray(arr):
    """
    Find maximum subarray sum for circular arrays.
    
    For circular arrays, the maximum subarray can be either:
    1. A normal subarray (standard Kadane's)
    2. A wrapping subarray (total_sum - minimum subarray sum)
    
    Special case: If all numbers are negative, return the maximum single element.
    
    Args:
        arr (list): List of integers
        
    Returns:
        int: Maximum circular subarray sum
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not arr:
        return 0
    
    # Case 1: Standard Kadane's (non-circular maximum)
    max_kadane = max_subarray_kadane(arr)
    
    # Case 2: Circular maximum
    # Calculate total sum
    total_sum = sum(arr)
    
    # Find minimum subarray sum by inverting signs and using Kadane's
    min_subarray = -max_subarray_kadane([-num for num in arr])
    
    # Circular maximum is total - minimum subarray
    # But if all numbers are negative, min_subarray = total_sum,
    # so circular_max would be 0, which is wrong. Handle this case.
    if min_subarray == 0:
        return max_kadane
    
    circular_max = total_sum + min_subarray
    
    # Return maximum of both cases
    return max(max_kadane, circular_max)


if __name__ == "__main__":
    test_arrays = [
        [−2,1,−3,4,−1,2,1,−5,4],     # classic example, expected: 6
        [1],                           # single element, expected: 1
        [5,4,-1,7,8],                  # expected: 23
        [-1,-2,-3,-4],                 # all negative, expected: -1
        [2,-1,2,3,-2],                 # expected: 5 (circular)
    ]
    
    for arr in test_arrays:
        standard = max_subarray_kadane(arr)
        with_idx = max_subarray_with_indices(arr)
        circular = max_circular_subarray(arr)
        
        print(f"Array: {arr}")
        print(f"  Standard Kadane: {standard}")
        print(f"  With indices: {with_idx[0]} (subarray: {arr[with_idx[1]:with_idx[2]+1]})")
        print(f"  Circular: {circular}")
        print()
