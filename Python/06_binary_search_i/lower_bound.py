"""
Binary Search I - Lower bound
Session 7, 2 hours

Problem: Given a sorted array arr and a target value, find the lower bound.
The lower bound is the first index i such that arr[i] >= target.
If all elements are smaller than target, return the length of the array.

Algorithm (Binary Search):
- Initialize left = 0, right = len(arr) - 1, result = len(arr)
- While left <= right:
  - mid = left + (right - left) // 2
  - If arr[mid] >= target: result = mid, search left half (right = mid - 1)
  - Else: search right half (left = mid + 1)
- Return result

Time Complexity: O(log n)
Space Complexity: O(1)

Key Insight: Lower bound finds the first position where element can be inserted
without breaking the sorted order. Equivalent to bisect_left in Python.
"""

def lower_bound(arr, target):
    """
    Find the lower bound of target in a sorted array.
    
    Args:
        arr (list): Sorted list of elements
        target: Element to find lower bound for
        
    Returns:
        int: First index i such that arr[i] >= target, or len(arr) if all elements < target
        
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> lower_bound([1, 2, 4, 4, 4, 5], 4)
        2  # first occurrence of 4 is at index 2
    """
    left = 0
    right = len(arr) - 1
    result = len(arr)  # Default if all elements < target
    
    while left <= right:
        mid = left + (right - left) // 2  # Avoid potential overflow
        
        if arr[mid] >= target:
            result = mid  # Potential answer, search left for earlier occurrence
            right = mid - 1
        else:
            left = mid + 1
    
    return result


def lower_bound_with_insertion_info(arr, target):
    """
    Find lower bound and return insertion position info.
    
    Args:
        arr (list): Sorted list
        target: Target value
        
    Returns:
        tuple: (lower_bound_index, would_insert_at_same_index)
    """
    lb = lower_bound(arr, target)
    # Check if target exists at the lower bound position
    exists = lb < len(arr) and arr[lb] == target
    return lb, exists


if __name__ == "__main__":
    test_arrays = [
        ([1, 2, 4, 4, 4, 5], 4, 2),
        ([1, 3, 5, 7], 5, 2),
        ([1, 3, 5, 7], 0, 0),   # target smaller than all elements
        ([1, 3, 5, 7], 9, 4),   # target larger than all elements
        ([2, 2, 2, 2], 2, 0),   # all elements same
        ([], 5, 0),             # empty array
    ]
    
    for arr, target, expected in test_arrays:
        result = lower_bound(arr, target)
        print(f"Array: {arr}, Target: {target}")
        print(f"  Lower bound: {result} (expected: {expected})")
        assert result == expected, f"Mismatch for {arr}, {target}"
