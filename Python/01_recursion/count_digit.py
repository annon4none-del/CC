"""
Recursion - Count digit
Session 2, 2 hours

Problem: Count the number of digits in a given integer using recursion.

Algorithm:
- Base case: if n == 0, return 0 (but handle the special case where n == 0 itself has 1 digit)
- Actually, for n == 0, we should return 1
- Recursive case: return 1 + count_digit(n // 10)
- Handle negative numbers by taking absolute value

Important edge case: if the original number is 0, the count should be 1.

Time Complexity: O(log10 n) - number of digits
Space Complexity: O(log10 n) - recursion stack depth
"""

def count_digit(n):
    """
    Count the number of digits in an integer using recursion.
    
    Args:
        n (int): Integer (can be negative or zero)
        
    Returns:
        int: Number of digits in n
    """
    # Handle zero case specially
    if n == 0:
        return 1
    
    # Handle negative numbers
    n = abs(n)
    
    # Base case: single digit number
    if n < 10:
        return 1
    
    # Recursive case: count remaining digits + 1 for current digit
    return 1 + count_digit(n // 10)


def count_digit_iterative(n):
    """
    Count digits using iteration.
    
    Args:
        n (int): Integer
        
    Returns:
        int: Number of digits
    """
    n = abs(n)
    if n == 0:
        return 1
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count


if __name__ == "__main__":
    test_values = [0, 5, 123, 1000, -4567, 1000000]
    for val in test_values:
        rec_result = count_digit(val)
        iter_result = count_digit_iterative(val)
        print(f"count_digit({val}) = {rec_result} (recursive) = {iter_result} (iterative)")
        assert rec_result == iter_result, f"Mismatch for {val}"
