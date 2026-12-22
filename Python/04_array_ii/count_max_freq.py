"""
Array II - Count elements with maximum frequency
Session 5, 2 hours

Problem: Given an array, count elements that have the maximum frequency.
If multiple elements have the same maximum frequency, count all of them.

Algorithm (Hash Map):
- Count frequency of each element using dictionary
- Find the maximum frequency
- Count how many elements have this maximum frequency

Time Complexity: O(n) - single pass to count + O(n) to find max + O(n) to count
Space Complexity: O(n) - dictionary storage

Alternative: Could use Counter from collections for cleaner code.

Note: This is different from "find the element with maximum frequency" - this counts
how many elements share the maximum frequency.
"""

def count_max_frequency(arr):
    """
    Count how many elements have the maximum frequency in the array.
    
    Args:
        arr (list): List of elements
        
    Returns:
        int: Number of elements that have the maximum frequency
        
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        >>> count_max_frequency([1, 2, 2, 3, 3, 3])
        1  # Only '3' has frequency 3 (maximum)
        >>> count_max_frequency([1, 1, 2, 2])
        2  # Both '1' and '2' have frequency 2 (maximum)
    """
    if not arr:
        return 0
    
    # Count frequency of each element
    frequency = {}
    for num in arr:
        frequency[num] = frequency.get(num, 0) + 1
    
    # Find the maximum frequency
    max_freq = max(frequency.values())
    
    # Count how many elements have this maximum frequency
    count = sum(1 for freq in frequency.values() if freq == max_freq)
    
    return count


def count_max_frequency_collections(arr):
    """
    Same function using collections.Counter (cleaner implementation).
    
    Args:
        arr (list): List of elements
        
    Returns:
        int: Number of elements with maximum frequency
        
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    from collections import Counter
    
    if not arr:
        return 0
    
    freq = Counter(arr)
    max_freq = max(freq.values())
    count = sum(1 for f in freq.values() if f == max_freq)
    
    return count


if __name__ == "__main__":
    test_arrays = [
        [1, 2, 2, 3, 3, 3],          # expected: 1 (only 3 has freq 3)
        [1, 1, 2, 2],                # expected: 2 (both 1 and 2 have freq 2)
        [5],                          # expected: 1
        [1, 2, 3, 4, 5],             # expected: 5 (all have freq 1)
        [1, 1, 1, 2, 2, 3],          # expected: 1 (only 1 has freq 3)
    ]
    
    for arr in test_arrays:
        result1 = count_max_frequency(arr)
        result2 = count_max_frequency_collections(arr)
        
        print(f"Array: {arr}")
        print(f"  Custom implementation: {result1}")
        print(f"  Collections.Counter: {result2}")
        assert result1 == result2, f"Mismatch for {arr}"
