"""
Recursion - Find Factorial
Session 2, 2 hours

Problem: Calculate the factorial of a non-negative integer n.
The factorial of n (denoted as n!) is the product of all positive integers
less than or equal to n. By convention, 0! = 1.

Algorithm:
- Base case: if n <= 1, return 1
- Recursive case: return n * factorial(n-1)

Time Complexity: O(n) - makes n recursive calls
Space Complexity: O(n) - call stack depth of n
"""

def factorial_recursive(n):
    """
    Calculate factorial using recursion.
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: n!
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def factorial_iterative(n):
    """
    Calculate factorial using iteration.
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: n!
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    # Test both implementations
    test_values = [0, 1, 5, 10]
    for val in test_values:
        rec_result = factorial_recursive(val)
        iter_result = factorial_iterative(val)
        print(f"factorial({val}) = {rec_result} (recursive) = {iter_result} (iterative)")
        assert rec_result == iter_result, f"Mismatch for {val}"
