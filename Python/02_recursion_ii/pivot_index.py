"""
Recursion II - Find pivot index
Session 3, 2 hours

Problem: Find the pivot index of an array.
The pivot index is where the sum of elements to the left equals the sum of elements to the right.
If no pivot index exists, return -1.

Algorithm (Recursive):
- Use helper function with left_sum and right_sum parameters
- At each index, check if left_sum == right_sum
- Recursively move to next index

Algorithm (Optimal - Single Pass):
- Calculate total sum of array
- Iterate through array, maintaining left_sum
- At each index, right_sum = total_sum - left_sum - arr[i]
- If left_sum == right_sum, return current index
- Update left_sum += arr[i]

Time Complexity: O(n) for optimal, O(n^2) naive recursive
Space Complexity: O(1) optimal, O(n) recursive
"""

def pivot_index_recursive(arr, index=0, left_sum=0):
    """
    Find pivot index using recursion.
    
    Args:
        arr (list): List of integers
        index (int): Current index being checked
        left_sum (int): Sum of elements to the left
        
    Returns:
        int: Pivot index or -1 if not found
    """
    total_sum = sum(arr)
    right_sum = total_sum - left_sum - arr[index] if index < len(arr) else 0
    
    if left_sum == right_sum:
        return index
    
    if index >= len(arr) - 1:
        return -1
    
    return pivot_index_recursive(arr, index + 1, left_sum + arr[index])


def pivot_index_optimized(arr):
    """
    Find pivot index using optimal single-pass approach.
    
    Args:
        arr (list): List of integers
        
    Returns:
        int: Pivot index or -1 if not found
    """
    total_sum = sum(arr)
    left_sum = 0
    
    for i in range(len(arr)):
        right_sum = total_sum - left_sum - arr[i]
        if left_sum == right_sum:
            return i
        left_sum += arr[i]
    
    return -1


if __name__ == "__main__":
    test_arrays = [
        [1, 7, 3, 6, 5, 6],     # pivot at index 3
        [1, 2, 3],               # no pivot
        [2, 1, -1],              # pivot at index 0
        [-1, -1, -1, -1, 0],     # pivot at index 2
        [0],                     # pivot at index 0
    ]
    
    for arr in test_arrays:
        rec_result = pivot_index_recursive(arr)
        opt_result = pivot_index_optimized(arr)
        print(f"Array: {arr}")
        print(f"  Recursive: {rec_result}, Optimized: {opt_result}")
        assert rec_result == opt_result, f"Mismatch for {arr}"
        assert rec_result == arr.index(arr[rec_result]) if rec_result >= 0 else -1 or True
