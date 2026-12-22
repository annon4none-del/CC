"""
Recursion - Sum of array using recursion
Session 2, 2 hours

Problem: Calculate the sum of all elements in an array using recursion.

Algorithm:
- Base case: if array is empty, return 0
- Recursive case: return first element + sum of rest of array

Can be implemented by passing index or by slicing the array.

Time Complexity: O(n) - processes n elements
Space Complexity: O(n) - recursion stack depth
"""

def sum_array_recursive(arr, index=0):
    """
    Calculate sum of array elements using recursion.
    
    Args:
        arr (list): List of numbers
        index (int): Current index (default: 0)
        
    Returns:
        int/float: Sum of all elements
    """
    # Base case: reached end of array
    if index >= len(arr):
        return 0
    
    # Recursive case: current element + sum of remaining
    return arr[index] + sum_array_recursive(arr, index + 1)


def sum_array_slice_recursive(arr):
    """
    Calculate sum using array slicing (less efficient but simpler).
    
    Args:
        arr (list): List of numbers
        
    Returns:
        int/float: Sum of all elements
    """
    # Base case: empty array
    if not arr:
        return 0
    
    # Recursive case: first element + sum of rest (slice)
    return arr[0] + sum_array_slice_recursive(arr[1:])


if __name__ == "__main__":
    test_arrays = [
        [],
        [5],
        [1, 2, 3],
        [10, -2, 3, 4],
        [100, 200, 300, 400, 500]
    ]
    
    for arr in test_arrays:
        rec_result = sum_array_recursive(arr)
        slice_result = sum_array_slice_recursive(arr)
        print(f"Array: {arr}")
        print(f"  sum_array_recursive: {rec_result}")
        print(f"  sum_array_slice_recursive: {slice_result}")
        assert rec_result == slice_result == sum(arr), f"Mismatch for {arr}"
