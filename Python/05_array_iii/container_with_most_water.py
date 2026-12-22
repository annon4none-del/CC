"""
Array III - Container with most water
Session 6, 2 hours

Problem: Given n non-negative integers a1, a2, ..., an where each represents a point
at coordinate (i, ai). n vertical lines are drawn such that the two endpoints of line i
are at (i, 0) and (i, ai). Find two lines that together with the x-axis form a container,
that holds the most water.

Algorithm (Two Pointer - Optimal):
- Start with two pointers: left at 0, right at n-1
- Calculate area = min(height[left], height[right]) * (right - left)
- Move the pointer pointing to the shorter line inward
- Reason: The area is limited by the shorter line, so moving the taller line won't
  increase the area (width decreases, height stays same or decreases)
- Continue until pointers meet

Time Complexity: O(n) - single pass with two pointers
Space Complexity: O(1) - constant extra space
"""

def max_area_two_pointer(height):
    """
    Find maximum water container using two-pointer approach.
    
    Args:
        height (list): List of non-negative integers representing line heights
        
    Returns:
        int: Maximum amount of water the container can store
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> max_area_two_pointer([1,8,6,2,5,4,8,3,7])
        49  # between indices 1 (height 8) and 8 (height 7)
    """
    if len(height) < 2:
        return 0
    
    left = 0
    right = len(height) - 1
    max_area = 0
    
    while left < right:
        # Calculate current area
        current_height = min(height[left], height[right])
        current_width = right - left
        current_area = current_height * current_width
        
        # Update maximum area found
        max_area = max(max_area, current_area)
        
        # Move the pointer pointing to the shorter line
        # Why: The area is limited by the shorter line. Moving the taller line
        # won't increase the area because the height is constrained by the shorter line
        # and the width is decreasing.
        if height[left] < height[right]:
            left += 1  # Move left inward
        else:
            right -= 1  # Move right inward
    
    return max_area


def max_area_brute_force(height):
    """
    Find maximum water container using brute force (for comparison).
    
    Args:
        height (list): List of non-negative integers
        
    Returns:
        int: Maximum water container
        
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    max_area = 0
    n = len(height)
    
    for i in range(n):
        for j in range(i + 1, n):
            current_area = min(height[i], height[j]) * (j - i)
            max_area = max(max_area, current_area)
    
    return max_area


if __name__ == "__main__":
    test_heights = [
        [1, 8, 6, 2, 5, 4, 8, 3, 7],     # expected: 49
        [1, 1],                            # expected: 1
        [4, 3, 2, 1, 4],                   # expected: 16
        [1, 2, 1],                         # expected: 2
        [1, 2, 4, 3],                      # expected: 4
    ]
    
    for heights in test_heights:
        opt_result = max_area_two_pointer(heights)
        brute_result = max_area_brute_force(heights)
        
        print(f"Heights: {heights}")
        print(f"  Two-pointer: {opt_result}")
        print(f"  Brute force: {brute_result}")
        assert opt_result == brute_result, f"Mismatch for {heights}"
