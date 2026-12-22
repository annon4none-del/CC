"""
Binary Search I - Koko eating bananas
Session 7, 2 hours

Problem: Koko loves to eat bananas. There are n piles of bananas, the i-th pile has 
piles[i] bananas. The guards have gone and will return in h hours. Koko can decide her 
banana eating speed of k bananas per hour. Each hour, she chooses some pile of bananas 
and eats k bananas from that pile. If the pile has less than k bananas, she eats all of 
them and won't eat any more bananas this hour.

Koko wants to eat all bananas within h hours. Return the minimum integer k such that she 
can eat all bananas within h hours.

Algorithm (Binary Search on Answer):
- The answer k is between 1 and max(piles) (eating entire fastest pile per hour)
- Binary search for the minimum k:
  - For a given k, calculate total hours needed: sum(ceil(pile / k) for pile in piles)
  - If total_hours <= h: k is feasible, try smaller k (right half)
  - Else: k is too small, need larger k (left half)

Time Complexity: O(n log m) where n = len(piles), m = max(piles)
Space Complexity: O(1)

Key Insight: 
- We're searching for the minimum speed k
- Binary search range: [1, max(piles)]
- To eat a pile of size p at speed k, need ceil(p/k) hours = (p + k - 1) // k
"""

import math

def min_eating_speed(piles, h):
    """
    Find minimum eating speed k using binary search.
    
    Args:
        piles (list): List of integers representing banana piles
        h (int): Maximum hours available
        
    Returns:
        int: Minimum eating speed k bananas per hour
        
    Time Complexity: O(n log m) where n = len(piles), m = max(piles)
    Space Complexity: O(1)
    
    Example:
        >>> min_eating_speed([3, 6, 7, 11], 8)
        4
    """
    if not piles:
        return 0
    
    # Binary search range
    left = 1  # Minimum possible speed
    right = max(piles)  # Maximum possible speed (eat fastest pile in 1 hour)
    result = right  # Initialize with maximum
    
    while left <= right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        # Calculate total hours needed at speed mid
        total_hours = 0
        for pile in piles:
            # ceil(pile / mid) = (pile + mid - 1) // mid
            total_hours += (pile + mid - 1) // mid
        
        if total_hours <= h:
            # k = mid is feasible, try smaller values
            result = mid
            right = mid - 1
        else:
            # k = mid is too slow, need faster speed
            left = mid + 1
    
    return result


def min_eating_speed_brute_force(piles, h):
    """
    Find minimum speed using linear search (for comparison).
    
    Args:
        piles (list): List of integers
        h (int): Maximum hours
        
    Returns:
        int: Minimum eating speed
        
    Time Complexity: O(n * m) where m = max(piles) - typically much slower
    Space Complexity: O(1)
    """
    for k in range(1, max(piles) + 1):
        total_hours = sum((pile + k - 1) // k for pile in piles)
        if total_hours <= h:
            return k
    return max(piles)


if __name__ == "__main__":
    test_cases = [
        ([3, 6, 7, 11], 8, 4),
        ([30, 11, 23, 4, 20], 6, 23),
        ([30, 11, 23, 4, 20], 5, 30),
        ([1, 1, 1, 1], 4, 1),
        ([1000000000], 2, 1000000000),
    ]
    
    for piles, h, expected in test_cases:
        binary_result = min_eating_speed(piles, h)
        brute_result = min_eating_speed_brute_force(piles, h)
        
        print(f"Piles: {piles}, Hours: {h}")
        print(f"  Binary search: {binary_result}")
        print(f"  Linear search: {brute_result}")
        print(f"  Expected: {expected}")
        assert binary_result == expected, f"Binary search mismatch for {piles}, {h}"
        assert brute_result == expected, f"Linear search mismatch for {piles}, {h}"
