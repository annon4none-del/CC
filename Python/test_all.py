"""Test script to verify created solutions"""
import sys
import os

sys.path.insert(0, os.getcwd())

# Test Recursion
from 01_recursion.factorial import factorial_recursive, factorial_iterative
from 01_recursion.power import power_recursive, power_iterative
from 01_recursion.count_digit import count_digit
from 01_recursion.sum_array import sum_array_recursive
from 02_recursion_ii.fibonacci import fibonacci_iterative
from 02_recursion_ii.tower_of_hanoi import tower_of_hanoi, tower_of_hanoi_moves

# Test factorial
assert factorial_recursive(5) == 120, "factorial_recursive failed"
assert factorial_iterative(5) == 120, "factorial_iterative failed"
print("✓ Factorial recursive and iterative")

# Test power
assert power_recursive(2, 3) == 8, "power_recursive failed"
assert power_iterative(2, 3) == 8, "power_iterative failed"
print("✓ Power recursive and iterative")

# Test count_digit
assert count_digit(0) == 1, "count_digit(0) failed"
assert count_digit(123) == 3, "count_digit(123) failed"
assert count_digit(-4567) == 4, "count_digit(-4567) failed"
print("✓ Count digit")

# Test sum_array
assert sum_array_recursive([1, 2, 3]) == 6, "sum_array_recursive failed"
assert sum_array_recursive([]) == 0, "sum_array_empty failed"
print("✓ Sum array recursive")

# Test fibonacci
assert fibonacci_iterative(10) == 55, "fibonacci_iterative failed"
print("✓ Fibonacci iterative")

# Test tower of hanoi
moves = tower_of_hanoi(2)
assert moves == 3, "tower_of_hanoi(2) failed, expected 3"
print("✓ Tower of Hanoi moves count")

moves = tower_of_hanoi(3)
assert moves == 7, "tower_of_hanoi(3) failed, expected 7"
print("✓ Tower of Hanoi moves count (n=3)")

# Test lower bound
from 06_binary_search_i.lower_bound import lower_bound
assert lower_bound([1, 2, 4, 4, 4, 5], 4) == 2, "lower_bound failed"
assert lower_bound([1, 3, 5, 7], 5) == 2, "lower_bound(5) failed"
assert lower_bound([1, 3, 5, 7], 0) == 0, "lower_bound(0) failed"
assert lower_bound([1, 3, 5, 7], 9) == 4, "lower_bound(9) failed"
print("✓ Lower bound")

# Test upper bound
from 06_binary_search_i.upper_bound import upper_bound
assert upper_bound([1, 2, 4, 4, 4, 5], 4) == 5, "upper_bound failed"
assert upper_bound([1, 3, 5, 7], 5) == 3, "upper_bound(5) failed"
print("✓ Upper bound")

# Test Koko eating bananas
from 06_binary_search_i.koko_eating_bananas import min_eating_speed
result = min_eating_speed([3, 6, 7, 11], 8)
assert result == 4, f"koko_eating_bananas failed, got {result}"
print("✓ Koko eating bananas")

# Test first bad version
from 06_binary_search_i.first_bad_version import first_bad_version
assert first_bad_version(5, 4) == 4, "first_bad_version failed"
assert first_bad_version(1, 1) == 1, "first_bad_version(1) failed"
print("✓ First bad version")

# Test Spiral traversal
from 08_matrix_i.spiral_traversal import spiral_traversa
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
result = spiral_traversa(matrix)
assert result == [1, 2, 3, 6, 9, 8, 7, 4, 5], f"spiral_traversa failed: {result}"
print("✓ Spiral traversal")

# Test Max subarray sum
from 03_array_i.max_subarray_sum import max_subarray_kadane
assert max_subarray_kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6, "max_subarray_kadane failed"
print("✓ Max subarray sum (Kadane's)")

# Test Two sum
from 04_array_ii.two_sum import two_sum_hashmap
result = two_sum_hashmap([2, 7, 11, 15], 9)
assert result == [0, 1], f"two_sum_hashmap failed: {result}"
print("✓ Two sum hashmap")

# Test Dutch flag
from 05_array_iii.dutch_flag import dutch_flag_sort
result = dutch_flag_sort([2, 0, 2, 1, 1, 0])
assert result == [0, 0, 1, 1, 2, 2], f"dutch_flag_sort failed: {result}"
print("✓ Dutch flag sort")

# Test Container with most water
from 05_array_iii.container_with_most_water import max_area_two_pointer
result = max_area_two_pointer([1, 8, 6, 2, 5, 4, 8, 3, 7])
assert result == 49, f"container_with_most_water failed: {result}"
print("✓ Container with most water")

# Test Trapping rain water
from 05_array_iii.trapping_rain_water import trap_two_pointers
result = trap_two_pointers([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
assert result == 6, f"trap_two_pointers failed: {result}"
print("✓ Trapping rain water (two pointers)")

# Test Search in rotated sorted array
from 07_binary_search_ii.search_rotated_sorted import search_rotated_sorted
result = search_rotated_sorted([4, 5, 6, 7, 0, 1, 2], 0)
assert result == 4, f"search_rotated_sorted failed: {result}"
print("✓ Search in rotated sorted array")

# Test Matrix median
from 09_matrix_ii.median_sorted_matrix import find_median_binary_search
matrix = [[1, 3, 5], [2, 6, 9], [3, 6, 9]]
result = find_median_binary_search(matrix)
assert result == 5, f"median_sorted_matrix failed: {result}"
print("✓ Matrix median")

# Test Row with max 1s
from 09_matrix_ii.rows_max_ones import rows_max_ones_binary_search
matrix = [[0, 1], [1, 1], [0, 0]]
result = rows_max_ones_binary_search(matrix)
assert result == (1, 2), f"rows_max_ones_binary_search failed: {result}"
print("✓ Row with max 1s")

# Test Rotate matrix
from 09_matrix_ii.rotate_matrix import rotate_matrix_layer_by_layer, rotate_matrix_transpose_reverse
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
mat1 = [row.copy() for row in matrix]
result1 = rotate_matrix_layer_by_layer(mat1)
assert result1 == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], f"rotate_matrix_layer_by_layer failed: {result1}"
mat2 = [row.copy() for row in matrix]
result2 = rotate_matrix_transpose_reverse(mat2)
assert result2 == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], f"rotate_matrix_transpose_reverse failed: {result2}"
print("✓ Rotate matrix (layer and transpose methods)")

print("\n" + "="*50)
print("ALL CORE TESTS PASSED!")
print("="*50)
