"""
Stack II - Asteroid collision
Session 18, 2 hours

Problem: We are given an array asteroids of integers representing asteroids in a line.
The absolute value of each asteroid represents its size, and the sign represents its direction 
(positive = right, negative = left). Each asteroid moves at the same speed.

Find out the state of the asteroids after all collisions. If two asteroids collide, the 
smaller one will explode. If both are the same size, both will explode. Two asteroids 
moving in the same direction will never meet.

Example 1:
Input: asteroids = [5, 10, -5]
Output: [5, 10]
Explanation: 10 and -5 collide resulting in 10. 5 and 10 never meet.

Example 2:
Input: asteroids = [8, -8]
Output: []
Explanation: 8 and -8 collide exploding each other.

Example 3:
Input: asteroids = [10, 2, -5]
Output: [10]
Explanation: 2 and -5 collide resulting in -5. 10 and -5 collide resulting in 10.

Example 4:
Input: asteroids = [-2, -1, 1, 2]
Output: [-2, -1, 1, 2]
Explanation: The asteroids -2 and -1 are moving left, while 1 and 2 are moving right.
Asteroids moving in the same direction never meet, so no collisions occur.

Algorithm (Using Stack - O(n) approach):
- Initialize empty stack
- For each asteroid in the array:
  - While stack is not empty and asteroid is moving left (negative) and 
    stack top is moving right (positive):
    - Calculate collision:
      - If abs(asteroid) > abs(stack.top()): asteroid survives, pop stack.top()
      - If abs(asteroid) < abs(stack.top()): asteroid explodes, break (don't push asteroid)
      - If abs(asteroid) == abs(stack.top()): both explode, pop stack.top() and break
    - If asteroid survives (not broken out of while loop), push it onto stack
  - If asteroid is moving right (positive) or no collision occurred: push onto stack

Time Complexity: O(n) - each asteroid pushed and popped at most once
Space Complexity: O(n) - for the stack

Key Insight:
- Collisions only happen when a left-moving asteroid (negative) meets a 
  right-moving asteroid (positive) that's to its left
- The stack maintains the surviving asteroids in order
- We need to handle three cases: asteroid wins, stack top wins, or both explode
- After all collisions, the stack contains the final state
"""

def asteroid_collision(asteroids):
    """
    Simulate asteroid collisions.
    
    Args:
        asteroids (list): List of integers representing asteroids
        
    Returns:
        list: The state of asteroids after all collisions
        
    Time Complexity: O(n) - each asteroid pushed/popped at most once
    Space Complexity: O(n) - for stack
    """
    stack = []
    
    for asteroid in asteroids:
        # asteroid is negative (moving left) - potential collision
        # stack top is positive (moving right) - potential collision
        while stack and asteroid < 0 < stack[-1]:
            # Collision between asteroid (moving left) and stack top (moving right)
            
            if abs(asteroid) > abs(stack[-1]):
                # Asteroid is larger, stack top explodes
                stack.pop()
                # Continue checking with new stack top
                continue
            elif abs(asteroid) < abs(stack[-1]):
                # Stack top is larger, asteroid explodes
                # Don't push asteroid, break out of while loop
                asteroid = None  # Mark as destroyed
                break
            else:
                # Both same size, both explode
                stack.pop()
                asteroid = None  # Mark as destroyed
                break
        
        # If asteroid survived (not destroyed), push onto stack
        if asteroid is not None:
            stack.append(asteroid)
    
    return stack


if __name__ == "__main__":
    test_cases = [
        ([5, 10, -5], [5, 10]),
        ([8, -8], []),
        ([10, 2, -5], [10]),
        ([-2, -1, 1, 2], [-2, -1, 1, 2]),
        ([-2, 1, 1, -2], []),  # Both -2 collide with 1s, then with each other
        ([1, -1], []),
        ([1, 1, -1, -1], []),  # All collide
        ([10, 2, -5], [10]),
    ]
    
    for asteroids, expected in test_cases:
        result = asteroid_collision(asteroids)
        print(f"asteroid_collision({asteroids}) = {result} (expected: {expected})")
        assert result == expected, f"Mismatch for {asteroids}"
    
    print("\nAll asteroid collision tests passed!")
