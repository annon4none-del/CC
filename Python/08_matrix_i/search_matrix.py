"""
Matrix Problems I - Searching elements in a matrix
Session 9, 2 hours

Problem: Write an efficient algorithm that searches for a value in an m x n matrix.
This matrix has the following properties:
- Integers in each row are sorted from left to right
- The first integer of each row is greater than the last integer of the previous row

Example:
Input:
matrix = [
  [1,   3,  5,  7],
  [10, 11, 16, 20],
  [23, 30, 34, 50]
]
target = 3
Output: true

Algorithm 1: Binary Search (Treat matrix as flattened array)
- Treat the 2D matrix as a 1D sorted array with m*n elements
- Map 1D index to 2D coordinates: row = idx // n, col = idx % n
- Standard binary search with O(log(m*n)) time

Algorithm 2: Staircase Search (Start from top-right)
- Start from top-right corner
- If target > current element: move down (eliminate current row)
- If target < current element: move left (eliminate current column)
- If target == current element: found
- Time complexity: O(m + n)

Algorithm 3: Row-by-Row Binary Search
- First, find which row could contain the target
- Then binary search within that row

Time Complexity: 
- Binary search approach: O(log(m * n))
- Staircase: O(m + n)
- Row-by-row: O(log m + log n) = O(log(m * n))

Key Insight: The matrix can be treated as a sorted 1D array because of the
row-wise and column-wise sorting properties.
"""

def search_matrix_binary_search(matrix, target):
    """
    Search in matrix using binary search (treat as flattened array).
    
    Args:
        matrix (list of list): m x n matrix with sorted rows
        target: Value to search for
        
    Returns:
        bool: True if target found, False otherwise
        
    Time Complexity: O(log(m * n))
    Space Complexity: O(1)
    """
    if not matrix or not matrix[0]:
        return False
    
    m = len(matrix)   # number of rows
    n = len(matrix[0])  # number of columns
    total = m * n  # total elements
    
    left = 0
    right = total - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        # Map 1D index to 2D coordinates
        row = mid // n
        col = mid % n
        
        element = matrix[row][col]
        
        if element == target:
            return True
        elif element < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return False


def search_matrix_staircase(matrix, target):
    """
    Search in matrix using staircase search (start from top-right).
    
    Args:
        matrix (list of list): m x n matrix
        target: Value to search for
        
    Returns:
        bool: True if target found, False otherwise
        
    Time Complexity: O(m + n)
    Space Complexity: O(1)
    """
    if not matrix or not matrix[0]:
        return False
    
    m = len(matrix)   # rows
    n = len(matrix[0])  # columns
    
    # Start from top-right corner
    row = 0
    col = n - 1
    
    while row < m and col >= 0:
        element = matrix[row][col]
        
        if element == target:
            return True
        elif element < target:
            # Target is greater, move down (eliminate current row)
            row += 1
        else:
            # Target is smaller, move left (eliminate current column)
            col -= 1
    
    return False


if __name__ == "__main__":
    test_matrix = [
        [1,   3,  5,  7],
        [10, 11, 16, 20],
        [23, 30, 34, 50]
    ]
    
    test_targets = [3, 13, 50, 1, 22, 0]
    
    print("Binary Search Approach:")
    for target in test_targets:
        result = search_matrix_binary_search(test_matrix, target)
        print(f"  Target {target}: {result}")
    
    print("\nStaircase Approach:")
    for target in test_targets:
        result = search_matrix_staircase(test_matrix, target)
        print(f"  Target {target}: {result}")
