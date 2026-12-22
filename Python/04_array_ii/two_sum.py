"""
Array II - Two sum
Session 5, 2 hours

Problem: Given an array of integers, return indices of the two numbers such that
they add up to a specific target.
You may assume that each input would have exactly one solution, and you may not
use the same element twice.

Algorithm (Hash Map - Optimal):
- Initialize empty dictionary to store {value: index}
- Iterate through array with index i and value num
- For each number, check if target - num exists in dictionary
  - If yes, return [dict[target - num], i] (the two indices)
  - If no, add num to dictionary with its index i

Time Complexity: O(n) - single pass through array
Space Complexity: O(n) - dictionary storage

Algorithm (Brute Force - for comparison):
- Nested loop checking all pairs
- Time: O(n^2), Space: O(1)

Algorithm (Two Pointer - for sorted array):
- Sort array with original indices
- Use left and right pointers
- Time: O(n log n) for sorting, Space: O(n)

Note: The problem typically returns indices, not the values themselves.
"""

def two_sum_hashmap(nums, target):
    """
    Find two indices whose values add up to target using hash map.
    
    Args:
        nums (list): List of integers
        target (int): Target sum
        
    Returns:
        list: [index1, index2] where nums[index1] + nums[index2] == target
        
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        >>> two_sum_hashmap([2, 7, 11, 15], 9)
        [0, 1]  # because nums[0] + nums[1] = 2 + 7 = 9
    """
    num_to_index = {}  # Maps value -> index
    
    for i, num in enumerate(nums):
        complement = target - num
        
        # Check if complement already seen
        if complement in num_to_index:
            return [num_to_index[complement], i]
        
        # Store current number's index
        num_to_index[num] = i
    
    # According to problem statement, there should always be a solution
    # But return empty list if not found
    return []


def two_sum_bruteforce(nums, target):
    """
    Find two indices using brute force approach (for comparison).
    
    Args:
        nums (list): List of integers
        target (int): Target sum
        
    Returns:
        list: [index1, index2] or empty list if not found
        
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


if __name__ == "__main__":
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([1, 2, 3, 4, 5], 9, [3, 4]),  # 4 + 5 = 9
    ]
    
    for nums, target, expected in test_cases:
        hashmap_result = two_sum_hashmap(nums, target)
        brute_result = two_sum_bruteforce(nums, target)
        
        print(f"Array: {nums}, Target: {target}")
        print(f"  Hash map: {hashmap_result}")
        print(f"  Brute force: {brute_result}")
        print(f"  Expected: {expected}")
        assert hashmap_result == expected, f"Hashmap mismatch for {nums}, {target}"
        assert brute_result == expected, f"Brute force mismatch for {nums}, {target}"
