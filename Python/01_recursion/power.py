"""
Recursion - Find Power of a Number
Session 2, 2 hours

Problem: Calculate x raised to the power n (x^n).
Given a base x and exponent n, compute the value of x^n.

Algorithm (Recursive - Binary Exponentiation):
- If n == 0, return 1 (x^0 = 1)
- If n is even, compute power(x, n/2) and square it
- If n is odd, compute x * power(x, n-1)

Algorithm (Iterative - Binary Exponentiation):
- Initialize result = 1
- While n > 0:
  - If n is odd, multiply result by x
  - Square x and halve n
- Return result

Time Complexity: O(log n) - binary exponentiation
Space Complexity: O(1) iterative, O(log n) recursive
"""

def power_recursive(x, n):
    """
    Calculate x^n using recursion with binary exponentiation.
    
    Args:
        x (float): Base
        n (int): Non-negative exponent
        
    Returns:
        float: x^n
    """
    if n == 0:
        return 1
    # Handle negative exponent
    if n < 0:
        return 1 / power_recursive(x, -n)
    # Binary exponentiation: if n is even
    half = power_recursive(x, n // 2)
    if n % 2 == 0:
        return half * half
    else:
        return x * half * half


def power_iterative(x, n):
    """
    Calculate x^n using iterative binary exponentiation.
    
    Args:
        x (float): Base
        n (int): Non-negative exponent
        
    Returns:
        float: x^n
    """
    if n < 0:
        return 1 / power_iterative(x, -n)
    result = 1
    while n > 0:
        if n % 2 == 1:
            result *= x
        x *= x
        n //= 2
    return result


if __name__ == "__main__":
    # Test both implementations
    test_cases = [
        (2, 0), (2, 1), (2, 3), (2, 10),
        (3, 0), (3, 4), (5, 3),
        (2, -3)  # negative exponent
    ]
    for x, n in test_cases:
        rec_result = power_recursive(x, n)
        iter_result = power_iterative(x, n)
        print(f"{x}^{n} = {rec_result} (recursive) = {iter_result} (iterative)")
        # Compare with Python's power for non-negative exponents
        if n >= 0:
            assert rec_result == iter_result == x ** n, f"Mismatch for {x}^{n}"
