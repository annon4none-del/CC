"""
Array II - Left/right rotate an array by k positions
Session 5, 2 hours

Problem: Rotate an array to the left or right by k positions.
- Left rotation by k: elements shift left, first k elements move to the end
- Right rotation by k: elements shift right, last k elements move to the beginning

Algorithm 1: Brute Force (rotate one step at a time)
- For k rotations, shift array by 1 position each time
- Time Complexity: O(n * k) or O(n * min(k, n-k))
- Space Complexity: O(1) if in-place

Algorithm 2: Using Reverse (Optimal)
- Reverse the whole array
- Reverse the first k elements (for right rotation) or last k elements (for left)
- Reverse the remaining elements
- Time Complexity: O(n)
- Space Complexity: O(1)

Algorithm 3: Using Extra Space
- Create new array and place elements at rotated positions
- Time Complexity: O(n)
- Space Complexity: O(n)

Key Insight: k can be larger than n, so we use k = k % n to handle full rotations.
For right rotation by k, we can think of it as left rotation by n-k.

Reverse function helper:
- Reverse array elements between indices start and end (inclusive)
"""

def reverse_subarray(arr, start, end):
    """
    Reverse elements of array between start and end indices (inclusive).
    
    Args:
        arr (list): Array to modify
        start (int): Starting index
        end (int): Ending index
        
    Returns:
        list: Modified array with subarray reversed
    """
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
    return arr


def rotate_right_optimal(arr, k):
    """
    Rotate array to the right by k positions using reverse algorithm (optimal).
    
    Args:
        arr (list): Array to rotate (modified in-place)
        k (int): Number of positions to rotate right
        
    Returns:
        list: Rotated array
        
    Time Complexity: O(n)
    Space Complexity: O(1) - in-place
    
    Example:
        >>> rotate_right_optimal([1, 2, 3, 4, 5, 6, 7], 3)
        [5, 6, 7, 1, 2, 3, 4]
    """
    n = len(arr)
    if n == 0:
        return arr
    
    # Handle k larger than array length
    k = k % n
    if k == 0:
        return arr
    
    # Step 1: Reverse the entire array
    reverse_subarray(arr, 0, n - 1)
    
    # Step 2: Reverse the first k elements
    reverse_subarray(arr, 0, k - 1)
    
    # Step 3: Reverse the remaining elements
    reverse_subarray(arr, k, n - 1)
    
    return arr


def rotate_left_optimal(arr, k):
    """
    Rotate array to the left by k positions using reverse algorithm.
    
    Args:
        arr (list): Array to rotate (modified in-place)
        k (int): Number of positions to rotate left
        
    Returns:
        list: Rotated array
        
    Time Complexity: O(n)
    Space Complexity: O(1) - in-place
    
    Example:
        >>> rotate_left_optimal([1, 2, 3, 4, 5, 6, 7], 3)
        [4, 5, 6, 7, 1, 2, 3]
    """
    n = len(arr)
    if n == 0:
        return arr
    
    # Handle k larger than array length
    k = k % n
    if k == 0:
        return arr
    
    # For left rotation, we can use reverse on:
    # 1. Reverse first k elements
    # 2. Reverse remaining n-k elements
    # 3. Reverse whole array
    
    # Step 1: Reverse first k elements
    reverse_subarray(arr, 0, k - 1)
    
    # Step 2: Reverse remaining n-k elements
    reverse_subarray(arr, k, n - 1)
    
    # Step 3: Reverse whole array
    reverse_subarray(arr, 0, n - 1)
    
    return arr


def rotate_right_extra_space(arr, k):
    """
    Rotate array to the right using extra space (for comparison).
    
    Args:
        arr (list): Array to rotate
        k (int): Number of positions to rotate right
        
    Returns:
        list: New rotated array
        
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    n = len(arr)
    if n == 0:
        return []
    
    k = k % n
    result = [0] * n
    
    for i in range(n):
        # New position for element at index i
        new_idx = (i - k) % n
        result[new_idx] = arr[i]
    
    return result


def rotate_left_extra_space(arr, k):
    """
    Rotate array to the left using extra space (for comparison).
    
    Args:
        arr (list): Array to rotate
        k (int): Number of positions to rotate left
        
    Returns:
        list: New rotated array
        
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    n = len(arr)
    if n == 0:
        return []
    
    k = k % n
    result = [0] * n
    
    for i in range(n):
        # New position for element at index i
        new_idx = (i + k) % n
        result[new_idx] = arr[i]
    
    return result


if __name__ == "__main__":
    test_arrays = [
        ([1, 2, 3, 4, 5, 6, 7], 3, "right"),
        ([1, 2, 3, 4, 5, 6, 7], 3, "left"),
        ([1, 2, 3, 4, 5], 7, "right"),  # k > n, should wrap around
        ([1, 2, 3, 4, 5], 7, "left"),   # k > n, should wrap around
        ([1, 2, 3, 4, 5, 6], 2, "right"),
    ]
    
    for arr, k, direction in test_arrays:
        arr_orig = arr.copy()
        
        if direction == "right":
            opt_result = rotate_right_optimal(arr_orig, k)
            extra_result = rotate_right_extra_space(arr, k)
        else:
            opt_result = rotate_left_optimal(arr_orig, k)
            extra_result = rotate_left_extra_space(arr, k)
        
        print(f"Array: {arr}, k={k}, direction={direction}")
        print(f"  Optimal (in-place): {opt_result}")
        print(f"  Extra space: {extra_result}")
        assert opt_result == extra_result, f"Mismatch for {arr}, {k}, {direction}"
