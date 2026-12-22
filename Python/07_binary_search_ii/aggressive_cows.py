"""
Binary Search II - Aggressive cows
Session 8, 2 hours

Problem: Given n houses located at positions on a straight line, determine the 
maximum minimum distance between k cows placed in these houses.
You need to place k cows in k different houses such that the minimum distance 
between any two cows is maximized.

Algorithm (Binary Search + Greedy):
- The answer (minimum distance) ranges from 0 to max_position - min_position
- Binary search on the answer (minimum distance)
- For a candidate distance 'd', use greedy approach to check if we can place k cows:
  - Place first cow at first house
  - For each subsequent house, if distance from last placed cow >= d, place cow there
  - If we can place k cows, distance d is feasible
- Binary search to find maximum feasible minimum distance

Time Complexity: O(n log (max_min_distance)) where n = number of houses
Space Complexity: O(1) - after sorting (which is O(n log n))

Key Insight:
- Sort the house positions first
- The greedy approach works because placing cows as far apart as possible
  while maintaining minimum distance maximizes the minimum distance
- If we can place k cows with distance d, we can also place them with any 
  smaller distance
"""

def aggressive_cows(positions, k):
    """
    Find maximum minimum distance between k cows placed in houses.
    
    Args:
        positions (list): List of house positions on a straight line
        k (int): Number of cows to place
        
    Returns:
        int: Maximum possible minimum distance between any two cows
        
    Time Complexity: O(n log n + n log(max_distance))
                    - O(n log n) for sorting
                    - O(n log(max_distance)) for binary search
    Space Complexity: O(1)
    
    Example:
        >>> aggressive_cows([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3)
        3
    """
    if not positions or k <= 0:
        return 0
    
    if k == 1:
        return 0  # Only one cow, no distance to measure
    
    # Sort the positions first
    positions = sorted(positions)
    n = len(positions)
    
    # Binary search range
    # Minimum possible distance: 0
    # Maximum possible distance: last position - first position
    left = 0
    right = positions[-1] - positions[0]
    result = 0
    
    def can_place_cows(min_dist):
        """
        Check if we can place k cows with at least min_dist distance apart.
        
        Args:
            min_dist (int): Minimum required distance between cows
            
        Returns:
            bool: True if k cows can be placed, False otherwise
        """
        # Place first cow at first house
        cows_placed = 1
        last_position = positions[0]
        
        for i in range(1, n):
            if positions[i] - last_position >= min_dist:
                # Place cow at this house
                cows_placed += 1
                last_position = positions[i]
                
                if cows_placed >= k:
                    return True
        
        return cows_placed >= k
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if can_place_cows(mid):
            # min_dist = mid is feasible, try larger distance
            result = mid
            left = mid + 1
        else:
            # min_dist = mid is too large, try smaller distance
            right = mid - 1
    
    return result


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3, 3),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 2, 9),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10, 1),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 2, 9),
        ([1], 1, 0),
        ([1, 5], 2, 4),
    ]
    
    for positions, k, expected in test_cases:
        result = aggressive_cows(positions, k)
        print(f"Positions: {positions}, Cows: {k}")
        print(f"  Max min distance: {result} (expected: {expected})")
        assert result == expected, f"Mismatch for {positions}, {k}"
