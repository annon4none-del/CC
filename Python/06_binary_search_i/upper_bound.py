"""
Binary Search I - Upper bound
Session 7, 2 hours

Problem: Given a sorted array arr and a target value, find the upper bound.
The upper bound is the first index i such that arr[i] > target.
If all elements are less than or equal to target, return the length of the array.

Algorithm (Binary Search):
- Initialize left = 0, right = len(arr) - 1, result = len(arr)
- While left <= right:
  - mid = left + (right - left) // 2
  - If arr[mid] > target: result = mid, search left half (right = mid - 1)
  - Else: search right half (left = mid + 1)
- Return result

Note the key difference from lower bound:
- Lower bound: arr[i] >= target (first element NOT less than target)
- Upper bound: arr[i] > target (first element strictly greater than target)

Relationship: 
- count of target = upper_bound - lower_bound
- upper_bound gives the position after the last occurrence of target

Time Complexity: O(log n)
Space Complexity: O(1)
"""

def upper_bound(arr, target):
    """
    Find the upper bound of target in a sorted array.
    
    Args:
        arr (list): Sorted list of elements
        target: Element to find upper bound for
        
    Returns:
        int: First index i such that arr[i] > target, or len(arr) if all elements <= target
        
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> upper_bound([1, 2, 4, 4, 4, 5], 4)
        5  # first index where arr[i] > 4 is index 5 (value 5)
    """
    left = 0
    right = len(arr) - 1
    result = len(arr)  # Default if all elements <= target
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] > target:
            result = mid  # Potential answer, search left for earlier occurrence
            right = mid - 1
        else:
            left = mid + 1
    
    return result


def upper_bound_with_count(arr, target):
    """
    Find both lower and upper bound and return count of target.
    
    Args:
        arr (list): Sorted list
        target: Target value
        
    Returns:
        tuple: (lower_bound, upper_bound, count_of_target)
    """
    lb = lower_bound(arr, target)
    ub = upper_bound(arr, target)
    count = ub - lb  # Number of occurrences of target
    return lb, ub, count


if __name__ == "__main__":
    test_arrays = [
        ([1, 2, 4, 4, 4, 5], 4, 5),   # upper bound of 4 is index 5
        ([1, 3, 5, 7], 5, 3),          # upper bound of 5 is index 3 (value 7)
        ([1, 3, 5, 7], 0, 0),          # target smaller than all
        ([1, 3, 5, 7], 9, 4),          # target larger than all
        ([2, 2, 2, 2], 2, 4),          # all elements same, upper bound = 4
        ([], 5, 0),                     # empty array
    ]
    
    for arr, target, expected in test_arrays:
        result = upper_bound(arr, target)
        print(f"Array: {arr}, Target: {target}")
        print(f"  Upper bound: {result} (expected: {expected})")
        assert result == expected, f"Mismatch for {arr}, {target}"
    
    # Additional test for count
    print("\n--- Count of target ---")
    arr = [1, 2, 2, 2, 3]
    target = 2
    lb, ub, count = upper_bound_with_count(arr, target)
    print(f"Array: {arr}, Target: {target}")
    print(f"  Lower bound: {lb}")
    print(f"  Upper bound: {ub}")
    print(f"  Count: {count} (expected: 3)")
    assert count == 3
