"""
Array III - Trapping rain water
Session 6, 2 hours

Problem: Given n non-negative integers representing an elevation map where the width
of each bar is 1, compute how much water it is able to trap after raining.

Algorithm 1: Two Pointer Approach (Optimal)
- Use two pointers left and right starting at both ends
- Track max_left and max_right seen so far
- At each step, process the side with smaller max
- Time Complexity: O(n), Space Complexity: O(1)
"""
def trap_two_pointers(height):
    if len(height) < 3:
        return 0
    left = 0
    right = len(height) - 1
    max_left = 0
    max_right = 0
    total_water = 0
    while left < right:
        if height[left] < height[right]:
            if height[left] >= max_left:
                max_left = height[left]
            else:
                total_water += max_left - height[left]
            left += 1
        else:
            if height[right] >= max_right:
                max_right = height[right]
            else:
                total_water += max_right - height[right]
            right -= 1
    return total_water

"""
Algorithm 2: Dynamic Programming (Left/Right max arrays)
- Precompute left_max[i] = max height from 0 to i
- Precompute right_max[i] = max height from i to n-1
- Water at index i = min(left_max[i], right_max[i]) - height[i]
- Time Complexity: O(n), Space Complexity: O(n)
"""
def trap_dp(height):
    n = len(height)
    if n < 3:
        return 0
    left_max = [0] * n
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(height[i], left_max[i-1])
    right_max = [0] * n
    right_max[n-1] = height[n-1]
    for i in range(n-2, -1, -1):
        right_max[i] = max(height[i], right_max[i+1])
    total_water = 0
    for i in range(1, n-1):
        water_level = min(left_max[i], right_max[i])
        if water_level > height[i]:
            total_water += water_level - height[i]
    return total_water

"""
Algorithm 3: Stack Approach (Monotonic decreasing stack)
- Use a stack to maintain indices of bars in decreasing order
- When current bar is higher than stack top, water can be trapped between current
  bar, stack top, and the new stack top
- Time Complexity: O(n), Space Complexity: O(n)
"""
def trap_stack(height):
    n = len(height)
    if n < 3:
        return 0
    total_water = 0
    stack = []  # Stores indices of bars in decreasing order
    for i in range(n):
        while stack and height[i] > height[stack[-1]]:
            top = stack.pop()
            if not stack:
                break
            distance = i - stack[-1] - 1
            bounded_height = min(height[i], height[stack[-1]]) - height[top]
            if bounded_height > 0:
                total_water += distance * bounded_height
        stack.append(i)
    return total_water