"""
Matrix Problems II - Rotating matrices by 90 degrees
Session 10, 2 hours

Problem: Given an n x n matrix, rotate it 90 degrees clockwise in-place.
Do not allocate another 2D matrix for rotation.

Algorithm 1: Layer-by-Layer Rotation
- Rotate the matrix layer by layer, starting from the outermost layer
- For each layer, perform a 4-way swap of elements
- Process elements in groups of 4 (one from each side of the current layer)

For a layer at index i (from 0 to n//2 - 1):
- The layer boundaries are: first = i, last = n - 1 - i
- For each element in the top row (except the last which is part of the next group):
  - Save top element
  - Move left element to top
  - Move bottom element to left
  - Move right element to bottom
  - Move saved top element to right
"""
def rotate_matrix_layer_by_layer(matrix):
    """
    Rotate matrix 90 degrees clockwise using layer-by-layer approach.

    Args:
        matrix (list of list): n x n matrix to rotate in-place

    Returns:
        list of list: Rotated matrix (same object, modified in-place)

    Time Complexity: O(n^2)
    Space Complexity: O(1)

    Example:
        >>> matrix = [[1,2,3],[4,5,6],[7,8,9]]
        >>> rotate_matrix_layer_by_layer(matrix)
        [[7,4,1],[8,5,2],[9,6,3]]
    """
    n = len(matrix)
    if n <= 1:
        return matrix

    # Process each layer
    for layer in range(n // 2):
        first = layer
        last = n - 1 - layer

        # Rotate elements in current layer
        for i in range(first, last):
            # Save top element
            top = matrix[first][i]

            # Move left element to top
            matrix[first][i] = matrix[last - i + first][first]

            # Move bottom element to left
            matrix[last - i + first][first] = matrix[last][last - i + first]

            # Move right element to bottom
            matrix[last][last - i + first] = matrix[i][last]

            # Move saved top element to right
            matrix[i][last] = top

    return matrix


"""
Algorithm 2: Transpose + Reverse
- Step 1: Transpose the matrix (swap matrix[i][j] with matrix[j][i])
- Step 2: Reverse each row
- This also rotates 90 degrees clockwise
- Time: O(n^2), Space: O(1)
"""
def rotate_matrix_transpose_reverse(matrix):
    """
    Rotate matrix 90 degrees clockwise using transpose + reverse method.

    Args:
        matrix (list of list): n x n matrix to rotate in-place

    Returns:
        list of list: Rotated matrix (same object, modified in-place)

    Time Complexity: O(n^2)
    Space Complexity: O(1)

    Example:
        >>> matrix = [[1,2,3],[4,5,6],[7,8,9]]
        >>> rotate_matrix_transpose_reverse(matrix)
        [[7,4,1],[8,5,2],[9,6,3]]
    """
    n = len(matrix)
    if n <= 1:
        return matrix

    # Step 1: Transpose the matrix
    # Swap matrix[i][j] with matrix[j][i] for all i < j
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for i in range(n):
        matrix[i].reverse()

    return matrix