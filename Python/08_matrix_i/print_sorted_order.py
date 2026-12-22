"""
Matrix Problems I - Printing elements in sorted order
Session 9, 2 hours

Problem: Given an n x n matrix where each of the rows and columns are sorted in 
ascending order, return the element that is kth smallest in the matrix.

Note: It is the kth smallest element in the sorted order, not the kth distinct element.

Example:
matrix = [
   [ 1,  5,  9],
   [10, 11, 13],
   [12, 13, 15]
],
k = 8
return 13

Algorithm 1: Min-Heap Approach
- Insert first element of each row into min-heap
- Extract minimum k times
- After each extraction, add next element from same row
- Time Complexity: O(k log n) where k <= n^2

Algorithm 2: Binary Search on Answer
- Binary search on value range [matrix[0][0], matrix[n-1][n-1]]
- Count how many elements are <= mid using matrix properties
- If count >= k, search left half; else search right half
- Count function: start from top-right, move left if > mid, down if <= mid
- Time Complexity: O(n log(range)) where range = max - min

Algorithm 3: QuickSort Partition
- Use QuickSelect-like algorithm
- Time Complexity: O(n^2) worst case, O(n) average

Key Insight: 
- The matrix being row and column sorted allows efficient counting:
  - For any value x, count elements <= x in O(n) time
  - Start from top-right, go left if value > mid, down if value <= mid
"""

def kth_smallest_min_heap(matrix, k):
    """
    Find kth smallest element using min-heap.
    
    Args:
        matrix (list of list): n x n matrix sorted row and column-wise
        k (int): kth smallest to find (1-indexed)
        
    Returns:
        int: kth smallest element
        
    Time Complexity: O(k log n)
    Space Complexity: O(n) - for heap
    """
    import heapq
    
    n = len(matrix)
    if n == 0 or k <= 0 or k > n * n:
        return None
    
    # Initialize min-heap with first element of each row
    # Format: (value, row_index, col_index)
    min_heap = []
    for i in range(n):
        heapq.heappush(min_heap, (matrix[i][0], i, 0))
    
    # Extract minimum k-1 times (kth will be the kth extraction)
    for _ in range(k - 1):
        val, row, col = heapq.heappop(min_heap)
        # Add next element from same row if available
        if col < n - 1:
            heapq.heappush(min_heap, (matrix[row][col + 1], row, col + 1))
    
    # The kth extraction
    result, _, _ = heapq.heappop(min_heap)
    return result


def kth_smallest_binary_search(matrix, k):
    """
    Find kth smallest element using binary search on answer.
    
    Args:
        matrix (list of list): n x n matrix sorted row and column-wise
        k (int): kth smallest to find (1-indexed)
        
    Returns:
        int: kth smallest element
        
    Time Complexity: O(n log(matrix[n-1][0] - matrix[0][n-1]))
    Space Complexity: O(1)
    """
    n = len(matrix)
    if n == 0 or k <= 0 or k > n * n:
        return None
    
    # Binary search on value range
    left = matrix[0][0]  # Smallest element
    right = matrix[n-1][n-1]  # Largest element
    
    def count_less_equal(mid):
        """
        Count how many elements in matrix are <= mid.
        Uses the matrix's sorted property starting from top-right.
        
        Args:
            mid: Value to count elements <= mid
            
        Returns:
            int: Number of elements <= mid
        """
        count = 0
        row = 0
        col = n - 1  # Start from top-right
        
        while row < n and col >= 0:
            if matrix[row][col] <= mid:
                # All elements in this row from 0 to col are <= mid
                count += col + 1
                row += 1  # Move to next row
            else:
                # Current element > mid, move left
                col -= 1
        
        return count
    
    # Binary search
    while left < right:
        mid = left + (right - left) // 2
        count = count_less_equal(mid)
        
        if count >= k:
            # kth smallest is <= mid, search left half
            right = mid
        else:
            # kth smallest is > mid, search right half
            left = mid + 1
    
    return left


if __name__ == "__main__":
    test_matrix = [
        [1,  5,  9],
        [10, 11, 13],
        [12, 13, 15]
    ]
    
    test_k = [1, 2, 4, 5, 8, 9]
    
    print("Min-Heap Approach:")
    for k in test_k:
        result = kth_smallest_min_heap(test_matrix, k)
        print(f"  k={k}: {result}")
    
    print("\nBinary Search Approach:")
    for k in test_k:
        result = kth_smallest_binary_search(test_matrix, k)
        print(f"  k={k}: {result}")
