"""
Binary Search II - Search in rotated sorted array II
Session 8, 2 hours

Problem: Follow up for "Search in Rotated Sorted Array":
Suppose an array sorted in ascending order is rotated at some pivot unknown to you
beforehand.
The array may contain duplicates.
Example: [2,5,6,0,0,1,2]

Write a function to determine if a given target is in the array.
Returns True if target is found, False otherwise.

Algorithm (Modified Binary Search with Duplicate Handling):
- Similar to search in rotated sorted array, but handle the case where
  nums[left] == nums[mid] == nums[right]
- In this case, we cannot determine which half is sorted, so we shrink the
  search space by moving both pointers
- Worst case time complexity: O(n) when there are many duplicates
- Average case: O(log n)

Key Insight:
- When nums[left] == nums[mid] == nums[right], we don't know which part
  is sorted, so we linearly shrink the search space
- Otherwise, use the same logic as search in rotated sorted array

Time Complexity: O(log n) average, O(n) worst case with many duplicates
Space Complexity: O(1)
"""

def search_rotated_sorted_ii(nums, target):
    """
    Search in rotated sorted array with duplicates.
    
    Args:
        nums (list): Rotated sorted array that may contain duplicates
        target: Value to search for
        
    Returns:
        bool: True if target is found, False otherwise
        
    Time Complexity: O(log n) average, O(n) worst case
    Space Complexity: O(1)
    
    Example:
        >>> search_rotated_sorted_ii([2,5,6,0,0,1,2], 0)
        True
    """
    if not nums:
        return False
    
    left = 0
    right = len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return True
        
        # Handle duplicates: when we can't determine which side is sorted
        if nums[left] == nums[mid] == nums[right]:
            # Can't determine sorted half, shrink from both ends
            left += 1
            right -= 1
        elif nums[left] <= nums[mid]:
            # Left half is sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            # Right half is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return False


if __name__ == "__main__":
    test_cases = [
        ([2, 5, 6, 0, 0, 1, 2], 0, True),
        ([2, 5, 6, 0, 0, 1, 2], 3, False),
        ([2, 5, 6, 0, 0, 1, 2], 2, True),
        ([2, 5, 6, 0, 0, 1, 2], 5, True),
        ([1, 1, 1, 1, 1, 1, 1], 1, True),
        ([1, 1, 1, 1, 1, 1, 1], 0, False),
        ([1, 1, 1, 2, 1, 1, 1], 2, True),
        ([1, 1, 1, 2, 1, 1, 1], 3, False),
        ([], 5, False),
    ]
    
    for nums, target, expected in test_cases:
        result = search_rotated_sorted_ii(nums, target)
        print(f"Array: {nums}, Target: {target}")
        print(f"  Found: {result} (expected: {expected})")
        assert result == expected, f"Mismatch for {nums}, {target}"
