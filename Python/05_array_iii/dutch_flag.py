"""
Array III - Sort 0, 1, and 2 (Dutch flag algorithm)
Session 6, 2 hours

Problem: Given an array containing only 0s, 1s, and 2s, sort the array in-place
so that 0s are on the left, 1s in the middle, and 2s on the right.

Dutch National Flag Algorithm (by Edsger Dijkstra):
- Use three pointers:
  - low: tracks the boundary of 0s (elements before low are 0)
  - mid: current element being examined (elements between low and mid are 1)
  - high: tracks the boundary of 2s (elements after high are 2)
  
- Algorithm:
  1. Initialize low = 0, mid = 0, high = n - 1
  2. While mid <= high:
     - If arr[mid] == 0: swap arr[low], arr[mid]; low += 1; mid += 1
     - If arr[mid] == 1: mid += 1
     - If arr[mid] == 2: swap arr[mid], arr[high]; high -= 1 (do not increment mid)
  
- Key insight: When we swap with high, we don't know what value comes to mid,
  so we re-examine it. When we swap with low, we know it's 0 so we can safely
  increment both low and mid.

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - in-place sorting
"""

def dutch_flag_sort(arr):
    """
    Sort array of 0s, 1s, and 2s using Dutch National Flag algorithm.
    
    Args:
        arr (list): List containing only 0, 1, and 2
        
    Returns:
        list: Sorted array (in-place modification)
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> dutch_flag_sort([2, 0, 2, 1, 1, 0])
        [0, 0, 1, 1, 2, 2]
    """
    n = len(arr)
    if n <= 1:
        return arr
    
    # Initialize three pointers
    low = 0      # boundary of 0s (elements before low are 0)
    mid = 0      # current element being examined
    high = n - 1  # boundary of 2s (elements after high are 2)
    
    while mid <= high:
        if arr[mid] == 0:
            # Current element is 0: swap with element at low pointer
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
            # We know arr[low-1] is 0, so we can safely increment both
        elif arr[mid] == 1:
            # Current element is 1: it's in the right place, move on
            mid += 1
        else:  # arr[mid] == 2
            # Current element is 2: swap with element at high pointer
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
            # Do NOT increment mid because we need to re-examine the new element
            # that was swapped from high position
    
    return arr


def dutch_flag_sort_visual(arr):
    """
    Sort with visualization of the pointer movement.
    
    Args:
        arr (list): List containing only 0, 1, and 2
        
    Returns:
        list: Sorted array
    """
    n = len(arr)
    low = 0
    mid = 0
    high = n - 1
    
    print(f"Initial: {arr} | low={low}, mid={mid}, high={high}")
    
    while mid <= high:
        print(f"Step: mid={mid}, arr[mid]={arr[mid]}, low={low}, high={high}")
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
        print(f"  -> {arr} | low={low}, mid={mid}, high={high}")
        print()
    
    return arr


if __name__ == "__main__":
    test_arrays = [
        [2, 0, 2, 1, 1, 0],
        [2, 0, 1],
        [0, 1, 2],
        [2, 2, 2, 1, 0, 0, 1],
        [1, 1, 0, 0, 2, 2],
    ]
    
    for arr in test_arrays:
        arr_copy = arr.copy()
        result = dutch_flag_sort(arr_copy)
        print(f"Array: {arr}")
        print(f"  Sorted: {result}")
        # Verify all 0s come before 1s before 2s
        # Find where 1s start and 2s start
        first_one = next((i for i, x in enumerate(result) if x == 1), len(result))
        first_two = next((i for i, x in enumerate(result) if x == 2), len(result))
        # All elements before first_one should be 0
        # All elements from first_one to first_two-1 should be 1
        # All elements from first_two onwards should be 2
        assert all(x == 0 for x in result[:first_one]), f"0s not at start: {result}"
        assert all(x == 1 for x in result[first_one:first_two]), f"1s not in middle: {result}"
        assert all(x == 2 for x in result[first_two:]), f"2s not at end: {result}"
        print()
