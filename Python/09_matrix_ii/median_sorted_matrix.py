"""
Matrix Problems II - Finding median in row-wise sorted matrix
Session 10, 2 hours

Problem: Given a row-wise sorted matrix of size r x c, find the median of the matrix.
The median is the element at position (r*c + 1)//2 in the sorted order of all elements.

Example:
Input:
matrix = [
  [1, 3, 5],
  [2, 6, 9],
  [3, 6, 9]
]
Output: 5 (all elements: 1,2,3,3,5,6,6,9,9, median is 5 at position 5)

Algorithm (Binary Search on Answer):
- Binary search on the value range [min_element, max_element]
- For candidate value 'mid', count how many elements are <= mid
- If count >= median_position, search left half (smaller values)
- Else search right half (larger values)
- Count function: for each row, use binary search (bisect_right) to count elements <= mid

Time Complexity: O(r * log(c) * log(range))) where range = max - min
Space Complexity: O(1)

Key Insight:
- The median position is at (r*c + 1) // 2 (1-indexed)
- We can count elements <= mid in each row using binary search
- This gives us O(log(range)) iterations of binary search on values
"""

import bisect

def find_median_binary_search(matrix):
    """
    Find median of row-wise sorted matrix using binary search on answer.
    
    Args:
        matrix (list of list): Row-wise sorted matrix
        
    Returns:
        int: Median element
        
    Time Complexity: O(r * log(c) * log(range)))
    Space Complexity: O(1)
    """
    if not matrix or not matrix[0]:
        return None
    
    r = len(matrix)   # number of rows
    c = len(matrix[0])  # number of columns
    total = r * c  # total elements
    median_pos = (total + 1) // 2  # 1-indexed position of median
    
    # Binary search on value range
    left = matrix[0][0]  # Minimum element (first row first column)
    right = matrix[r-1][c-1]  # Maximum element (last row last column)
    
    def count_le(mid):
        """Count elements <= mid in the matrix."""
        count = 0
        for i in range(r):
            # Use bisect_right to find number of elements <= mid in row i
            count += bisect.bisect_right(matrix[i], mid)
        return count
    
    # Binary search on value range
    while left < right:
        mid = left + (right - left) // 2
        count = count_le(mid)
        
        if count >= median_pos:
            # Median is <= mid, search left half
            right = mid
        else:
            # Median is > mid, search right half
            left = mid + 1
    
    return left


if __name__ == "__main__":
    test_matrices = [
        [
            [1, 3, 5],
            [2, 6, 9],
            [3, 6, 9]
        ],
        [
            [1, 2],
            [3, 4]
        ],
        [
            [1]
        ],
        [
            [1, 3, 5],
            [2, 4, 6],
            [7, 8, 9]
        ],
    ]
    
    for matrix in test_matrices:
        result = find_median_binary_search(matrix)
        total = len(matrix) * len(matrix[0])
        median_pos = (total + 1) // 2
        # Manually calculate to verify
        all_elements = []
        for row in matrix:
            all_elements.extend(row)
        all_elements.sort()
        expected = all_elements[median_pos - 1]
        print(f"Matrix: {matrix}")
        print(f"  Median (binary search): {result}")
        print(f"  Expected: {expected} (position {median_pos})")
        print(f"  All elements: {all_elements}")
        assert result == expected, f"Mismatch for {matrix}"
