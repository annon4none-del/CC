"""
Array I - Majority Element (Moore's voting algorithm)
Session 4, 2 hours

Problem: Find the majority element in an array.
The majority element is the element that appears more than ⌊n/2⌋ times.
You may assume that the majority element always exists in the array.

Moore's Voting Algorithm:
- Two-phase approach: Candidate selection + Verification
- Phase 1: Find a candidate for majority element
  - Initialize candidate = None, count = 0
  - For each element in array:
    - If count == 0: set candidate = element, count = 1
    - Else if element == candidate: count += 1
    - Else: count -= 1
- Phase 2: Verify the candidate actually is majority
  - Count occurrences of candidate in array
  - If count > n//2, candidate is majority; otherwise no majority

Key Insight: The majority element appears more than n/2 times, so it "outvotes"
all other elements combined. The algorithm cancels out different elements.

Time Complexity: O(n) - single pass for candidate + single pass for verification
Space Complexity: O(1) - only two variables
"""

def majority_element_moore(arr):
    """
    Find majority element using Moore's voting algorithm.
    
    Args:
        arr (list): List of elements
        
    Returns:
        The majority element (appears more than ⌊n/2⌋ times)
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> majority_element_moore([3,3,4,2,3,3,3])
        3
    """
    if not arr:
        return None
    
    # Phase 1: Find candidate
    candidate = None
    count = 0
    
    for num in arr:
        if count == 0:
            candidate = num
            count = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1
    
    # Phase 2: Verify candidate
    # Count occurrences of candidate
    actual_count = sum(1 for num in arr if num == candidate)
    
    # Majority must appear more than len(arr)//2 times
    if actual_count > len(arr) // 2:
        return candidate
    else:
        return None  # No majority element exists


def majority_element_hashmap(arr):
    """
    Find majority element using hash map (for comparison).
    
    Args:
        arr (list): List of elements
        
    Returns:
        The majority element
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for hash map
    """
    if not arr:
        return None
    
    frequency = {}
    n = len(arr)
    
    for num in arr:
        frequency[num] = frequency.get(num, 0) + 1
        # Early exit if we find majority
        if frequency[num] > n // 2:
            return num
    
    return None


if __name__ == "__main__":
    test_arrays = [
        [3, 3, 4, 2, 3, 3, 3],        # expected: 3 (appears 4/7 times)
        [2, 2, 1, 1, 1, 2, 2],        # expected: 2 (appears 4/7 times)
        [1],                           # expected: 1
        [6, 6, 6, 6, 6],              # expected: 6
        [1, 2, 3],                     # expected: any (but problem says majority exists)
    ]
    
    for arr in test_arrays:
        moore_result = majority_element_moore(arr)
        hashmap_result = majority_element_hashmap(arr)
        
        print(f"Array: {arr}")
        print(f"  Moore's algorithm: {moore_result}")
        print(f"  Hashmap approach: {hashmap_result}")
        print()
