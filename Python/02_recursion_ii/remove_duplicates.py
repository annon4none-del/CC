"""
Recursion II - Remove duplicates from sorted array
Session 3, 2 hours

Problem: Remove duplicates from a sorted array in-place and return the new length.
The array should be modified such that each element appears only once, and the
first k elements should contain the unique elements (where k is the new length).

Algorithm (Recursive):
- Use two-pointer approach with recursion
- Base case: when index reaches end of array
- Compare current element with next unique position
- Place non-duplicate at next position and recurse

Algorithm (Two-pointer Iterative - Optimal):
- Maintain slow pointer for position to place next unique element
- Fast pointer iterates through array
- If different from element at slow-1, place at slow position

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - in-place modification, O(n) recursive stack
"""

def remove_duplicates_recursive(arr, index=1, unique_pos=0):
    """
    Remove duplicates from sorted array using recursion.
    
    Args:
        arr (list): Sorted list of elements (modified in-place)
        index (int): Current scanning index (default: 1)
        unique_pos (int): Position to place next unique element (default: 0)
        
    Returns:
        int: New length of array without duplicates
    """
    # Base case: reached end of array
    if index >= len(arr):
        return unique_pos
    
    # If current element is different from the last unique element
    if arr[index] != arr[unique_pos]:
        # Place it at the next unique position
        unique_pos += 1
        arr[unique_pos] = arr[index]
    
    # Recurse to next element
    return remove_duplicates_recursive(arr, index + 1, unique_pos)


def remove_duplicates_iterative(arr):
    """
    Remove duplicates from sorted array using iterative two-pointer approach.
    
    Args:
        arr (list): Sorted list of elements (modified in-place)
        
    Returns:
        int: New length of array without duplicates
    """
    if not arr:
        return 0
    
    # slow pointer tracks position of unique elements
    unique_pos = 0
    
    for i in range(1, len(arr)):
        # If current element is different from last unique element
        if arr[i] != arr[unique_pos]:
            unique_pos += 1
            arr[unique_pos] = arr[i]
    
    # New length is unique_pos + 1
    return unique_pos + 1


if __name__ == "__main__":
    test_arrays = [
        [1, 1, 2],
        [0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
        [1, 1, 1, 1, 1],
        [1, 2, 3],
        [],
    ]
    
    for arr in test_arrays:
        # Make copy to preserve original for comparison
        arr_copy = arr.copy()
        rec_len = remove_duplicates_recursive(arr_copy)
        arr_copy2 = arr.copy()
        iter_len = remove_duplicates_iterative(arr_copy2)
        
        print(f"Array: {arr}")
        print(f"  Recursive: length={rec_len}, array={arr_copy[:rec_len]}")
        print(f"  Iterative: length={iter_len}, array={arr_copy2[:iter_len]}")
        
        # Verify results
        assert rec_len == iter_len, f"Length mismatch for {arr}"
        assert arr_copy[:rec_len] == arr_copy2[:iter_len], f"Array mismatch for {arr}"
