"""
Binary Search II - Search in rotated sorted array
Session 8, 2 hours

Problem: Suppose an array sorted in ascending order is rotated at some pivot 
unknown to you beforehand.
(i.e., [0,1,2,4,5,6,7] might become [4,5,6,7,0,1,2]).
Search for a target value in this array.
Return its index if found, otherwise return -1.

Algorithm (Modified Binary Search):
- Use binary search with modification to handle rotation
- At each step, determine which half is properly sorted
- Check if target lies within the sorted half
- If yes, search that half; otherwise search the other half

Key Insight:
- At least one half of the array is always sorted
- If nums[left] <= nums[mid]: left half is sorted
  - If nums[left] <= target < nums[mid]: search left half
  - Else: search right half
- Else: right half is sorted
  - If nums[mid] < target <= nums[right]: search right half
  - Else: search left half

Time Complexity: O(log n)
Space Complexity: O(1)
"""

def search_rotated_sorted(nums, target):
    """
    Search in rotated sorted array using modified binary search.
    
    Args:
        nums (list): Array sorted then rotated
        target: Value to search for
        
    Returns:
        int: Index of target if found, otherwise -1
        
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> search_rotated_sorted([4,5,6,7,0,1,2], 0)
        4
    """
    if not nums:
        return -1
    
    left = 0
    right = len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        
        # Check which half is sorted
        if nums[left] <= nums[mid]:
            # Left half is sorted
            if nums[left] <= target < nums[mid]:
                # Target is in left half
                right = mid - 1
            else:
                # Target is in right half
                left = mid + 1
        else:
            # Right half is sorted
            if nums[mid] < target <= nums[right]:
                # Target is in right half
                left = mid + 1
            else:
                # Target is in left half
                right = mid - 1
    
    return -1


if __name__ == "__main__":
    test_arrays = [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([4, 5, 6, 7, 0, 1, 2], 4, 0),
        ([4, 5, 6, 7, 0, 1, 2], 5, 1),
        ([1], 1, 0),
        ([1], 0, -1),
        ([2, 3, 1], 1, 2),
        ([5, 1, 3], 5, 0),
    ]
    
    for nums, target, expected in test_arrays:
        result = search_rotated_sorted(nums, target)
        print(f"Array: {nums}, Target: {target}")
        print(f"  Index: {result} (expected: {expected})")
        assert result == expected, f"Mismatch for {nums}, {target}"
