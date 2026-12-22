"""
Matrix Problems II - Identifying rows with maximum 1s
Session 10, 2 hours

Problem: Given a 2D array containing only 0s and 1s, where each row is sorted 
(all 1s appear after all 0s), find the row with the maximum number of 1s.

If there are multiple rows with the same maximum count, return the smallest index.

Algorithm 1: Binary Search on each row
- For each row, use binary search to find the first occurrence of 1
- Number of 1s = column_index - first_1_index
- Track row with maximum count
- Time Complexity: O(r * log c) where r = rows, c = columns

Algorithm 2: Optimal - Start from top-right corner
- Start at matrix[0][last_column]
- If current element is 1: move left (count this 1, and check row has more 1s)
- If current element is 0: move down (this row has no more 1s)
- Track the row with most 1s and the count
- Time Complexity: O(r + c) - much better than O(r * log c)

Key Insight:
- Since rows are sorted, we can use the sorted property to find first 1 efficiently
- The top-right corner approach exploits the sorted nature in O(r + c) time
- Start at (0, c-1), if 1 -> move left (and update best row), if 0 -> move down
"""

def rows_max_ones_binary_search(matrix):
    """
    Find row with maximum number of 1s using binary search.
    
    Args:
        matrix (list of list): 2D array with sorted rows (0s then 1s)
        
    Returns:
        tuple: (row_index, count_of_ones)
        
    Time Complexity: O(r * log c)
    Space Complexity: O(1)
    """
    if not matrix or not matrix[0]:
        return -1, 0
    
    r = len(matrix)
    c = len(matrix[0])
    max_count = -1
    max_row = -1
    
    for i in range(r):
        # Use binary search to find first index of 1
        # Since row is sorted 0s then 1s, bisect_left gives first 1 index
        col = bisect.bisect_left(matrix[i], 1)
        
        # Number of 1s = total columns - index of first 1
        count = c - col
        
        if count > max_count:
            max_count = count
            max_row = i
    
    return max_row, max_count


def rows_max_ones_optimal(matrix):
    """
    Find row with maximum number of 1s using optimal O(r + c) approach.
    
    Args:
        matrix (list of list): 2D array with sorted rows (0s then 1s)
        
    Returns:
        tuple: (row_index, count_of_ones)
        
    Time Complexity: O(r + c)
    Space Complexity: O(1)
    """
    if not matrix or not matrix[0]:
        return -1, 0
    
    r = len(matrix)
    c = len(matrix[0])
    
    # Start from top-right corner
    row = 0
    col = c - 1
    max_row = -1
    max_count = 0
    
    while row < r and col >= 0:
        if matrix[row][col] == 1:
            # Found a 1, this row has at least (col + 1) 1s (from col to end)
            # Actually count = c - col
            max_count = c - col
            max_row = row
            # Move left to check if there are more 1s in this row
            col -= 1
        else:
            # Current element is 0, this row has no more 1s to the right
            # Move down to next row
            row += 1
    
    return max_row, max_count


if __name__ == "__main__":
    test_matrices = [
        [
            [0, 1],
            [1, 1],
            [0, 0]
        ],
        [
            [1, 1, 1],
            [0, 0, 1],
            [0, 1, 1]
        ],
        [
            [0, 0],
            [0, 0]
        ],
        [
            [1, 1],
            [1, 1],
            [1, 1]
        ],
    ]
    
    for matrix in test_matrices:
        bs_result = rows_max_ones_binary_search(matrix)
        optimal_result = rows_max_ones_optimal(matrix)
        
        # Also calculate manually
        all_counts = []
        for i, row in enumerate(matrix):
            count = sum(row)
            all_counts.append(count)
        expected_row = all_counts.index(max(all_counts))
        expected_count = max(all_counts)
        
        print(f"Matrix: {matrix}")
        print(f"  Binary search: row={bs_result[0]}, count={bs_result[1]}")
        print(f"  Optimal:       row={optimal_result[0]}, count={optimal_result[1]}")
        print(f"  Expected:      row={expected_row}, count={expected_count}")
        
        assert bs_result == (expected_row, expected_count), f"Binary search mismatch"
        assert optimal_result == (expected_row, expected_count), f"Optimal mismatch"
