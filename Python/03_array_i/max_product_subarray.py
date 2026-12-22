"""
Array I - Maximum product subarray (based on Kadane's)
Session 4, 2 hours

Problem: Find the contiguous subarray within an array which has the largest product.

Unlike sum, product can become maximum when:
- Two negative numbers multiply to give a positive
- We need to track both maximum and minimum products at each position

Key Insight: At each position, the maximum product can come from:
1. Current element itself
2. Current element * previous maximum (if current is positive)
3. Current element * previous minimum (if current is negative, two negatives make positive)

Algorithm:
- Initialize current_max, current_min, and global_max all to arr[0]
- For each element from index 1:
  - If element is negative, swap current_max and current_min (because multiplying by negative swaps max/min)
  - current_max = max(num, current_max * num, current_min * num)
  - current_min = min(num, current_max * num, current_min * num)  # note: current_max may have been updated
  - global_max = max(global_max, current_max)

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - constant extra space
"""

def max_product_subarray(arr):
    """
    Find maximum product subarray.
    
    Args:
        arr (list): List of integers (can contain negative numbers and zeros)
        
    Returns:
        int: Maximum product of any contiguous subarray
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> max_product_subarray([2,3,-2,4])
        6  # subarray [2,3]
    """
    if not arr:
        return 0
    
    # Initialize with first element
    current_max = current_min = global_max = arr[0]
    
    for i in range(1, len(arr)):
        num = arr[i]
        
        # When num is negative, max and min swap roles
        # We need to use the old values for computation, so compute both simultaneously
        if num < 0:
            # Swap current_max and current_min
            current_max, current_min = current_min, current_max
        
        # Calculate new max and min
        # current_max can be: num itself, or num * old_current_max, or num * old_current_min
        current_max = max(num, current_max * num, current_min * num)
        current_min = min(num, current_max * num, current_min * num)
        
        # Update global maximum
        global_max = max(global_max, current_max)
    
    return global_max


def max_product_subarray_with_indices(arr):
    """
    Find maximum product subarray and return indices.
    
    Args:
        arr (list): List of integers
        
    Returns:
        tuple: (max_product, start_index, end_index)
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not arr:
        return 0, -1, -1
    
    current_max = current_min = global_max = arr[0]
    start = end = 0  # Best subarray indices
    temp_start = 0   # Current subarray start
    
    for i in range(1, len(arr)):
        num = arr[i]
        
        if num < 0:
            current_max, current_min = current_min, current_max
        
        # Compute new max
        temp_max = max(num, current_max * num, current_min * num)
        temp_min = min(num, current_max * num, current_min * num)
        
        # Update current_max and current_min
        current_max, current_min = temp_max, temp_min
        
        # Track indices when we find a new maximum
        if current_max > global_max or (current_max == global_max and num > arr[start]):
            global_max = current_max
            start = temp_start
            end = i
        
        # Reset temp_start when current_max becomes the number itself (start new subarray)
        if current_max == num:
            temp_start = i
    
    return global_max, start, end


if __name__ == "__main__":
    test_arrays = [
        [2, 3, -2, 4],         # expected: 6, subarray [2,3]
        [-2, 0, -1],           # expected: 0, or -1 depending on interpretation
        [1, 2, 3, 4],           # expected: 24
        [-2, 3, -4],           # expected: 24, subarray [-2,3,-4]
        [0, 2],                # expected: 2
    ]
    
    for arr in test_arrays:
        product = max_product_subarray(arr)
        print(f"Array: {arr}")
        print(f"  Maximum product: {product}")
        print()
