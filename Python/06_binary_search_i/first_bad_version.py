"""
Binary Search I - First bad version
Session 7, 2 hours

Problem: You are a product manager and currently developing a product. Unfortunately, 
the latest version of your product fails the quality check. Since each version is 
developed based on the previous version, all versions after a bad version are also bad.

Suppose you have n versions [1, 2, ..., n] and you want to find the first bad one,
which causes all the following ones to be bad.

You are given an API bool isBadVersion(version) which returns whether version is bad.
Implement a function to find the first bad version. Minimize the number of calls to the API.

Algorithm (Binary Search):
- Use binary search on version numbers [1, n]
- If mid is bad: first bad version is at mid or earlier, search left half
- If mid is good: first bad version is after mid, search right half
- Continue until left == right, which is the first bad version

Time Complexity: O(log n) - minimizes API calls
Space Complexity: O(1)

Note: In real implementation, isBadVersion would be provided as an API. 
Here we simulate it with a bad version parameter.
"""

def first_bad_version(n, bad_version):
    """
    Find the first bad version using binary search.
    
    Args:
        n (int): Total number of versions
        bad_version (int): The first bad version (simulated API target)
        
    Returns:
        int: The first bad version number
        
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> first_bad_version(5, 4)  # Versions 1-3 good, 4-5 bad
        4
    """
    left = 1
    right = n
    result = n  # Initialize with worst case
    
    while left <= right:
        # Use this formula to avoid potential overflow
        mid = left + (right - left) // 2
        
        # Simulate API call - in real code: isBadVersion(mid)
        # Here we check if mid >= bad_version
        if mid >= bad_version:
            # mid is bad, search left half including mid
            result = mid
            right = mid - 1
        else:
            # mid is good, search right half
            left = mid + 1
    
    return result


def is_bad_version(version, bad_version):
    """
    Simulated API: returns True if version is bad or later.
    
    Args:
        version (int): Version number to check
        bad_version (int): The first bad version
        
    Returns:
        bool: True if version >= bad_version
    """
    return version >= bad_version


if __name__ == "__main__":
    test_cases = [
        (5, 4, 4),   # n=5, first bad is 4
        (1, 1, 1),   # n=1, first bad is 1
        (10, 7, 7),  # n=10, first bad is 7
        (10, 1, 1),  # n=10, first bad is 1
        (10, 10, 10), # n=10, first bad is 10
    ]
    
    for n, bad_version, expected in test_cases:
        result = first_bad_version(n, bad_version)
        print(f"n={n}, bad_version={bad_version}")
        print(f"  First bad version: {result} (expected: {expected})")
        assert result == expected, f"Mismatch for n={n}, bad_version={bad_version}"
