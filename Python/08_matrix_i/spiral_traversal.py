"""
Matrix Problems I - Spiral traversal
Session 9, 2 hours

Problem: Given a matrix of m x n elements (m rows, n columns), return all elements 
of the matrix in spiral order.

Example:
Input:
[
 [ 1, 2, 3 ],
 [ 4, 5, 6 ],
 [ 7, 8, 9 ]
]
Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]

Algorithm (Layer-by-Layer Simulation):
- Traverse the matrix in layers, starting from the outermost layer
- For each layer, perform 4 steps:
  1. Left to right along top row
  2. Top to bottom along right column
  3. Right to left along bottom row (if there are multiple rows)
  4. Bottom to top along left column (if there are multiple columns)
- After completing a layer, move inward (adjust boundaries)
- Continue until all elements are traversed

Key Insight:
- Use four boundaries: top, bottom, left, right
- After traversing each side, adjust the corresponding boundary
- Stop when top > bottom or left > right

Time Complexity: O(m * n) - visit each element once
Space Complexity: O(1) extra space (output list doesn't count)
"""

def spiral_traverse(matrix):
    """
    Traverse matrix in spiral order.
    
    Args:
        matrix (list of list): m x n matrix
        
    Returns:
        list: Elements in spiral order
        
    Time Complexity: O(m * n)
    Space Complexity: O(1) extra space
    
    Example:
        >>> spiral_traverse([[1,2,3],[4,5,6],[7,8,9]])
        [1, 2, 3, 6, 9, 8, 7, 4, 5]
    """
    if not matrix or not matrix[0]:
        return []
    
    result = []
    top = 0
    bottom = len(matrix) - 1  # row index
    left = 0
    right = len(matrix[0]) - 1  # column index
    
    while top <= bottom and left <= right:
        # Step 1: Left to right along top row
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1  # Move top boundary down
        
        # Step 2: Top to bottom along right column
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1  # Move right boundary left
        
        # Step 3: Right to left along bottom row (if still within bounds)
        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1  # Move bottom boundary up
        
        # Step 4: Bottom to top along left column (if still within bounds)
        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1  # Move left boundary right
    
    return result


if __name__ == "__main__":
    test_matrices = [
        [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ],
        [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12]
        ],
        [
            [1]
        ],
        [
            [1, 2, 3]
        ],
        [
            [1],
            [2],
            [3]
        ],
    ]
    
    for matrix in test_matrices:
        result = spiral_traverse(matrix)
        print(f"Matrix: {matrix}")
        print(f"  Spiral: {result}")
        print()
