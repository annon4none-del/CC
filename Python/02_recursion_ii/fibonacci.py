"""
Recursion II - Fibonacci number
Session 3, 2 hours

Problem: Compute the n-th Fibonacci number.
The Fibonacci sequence: F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2) for n > 1.

Algorithm (Naive Recursion):
- Base cases: F(0) = 0, F(1) = 1
- Recursive case: return fibonacci(n-1) + fibonacci(n-2)
- Time complexity: O(2^n) - exponential, extremely inefficient

Algorithm (Memoization/Top-Down DP):
- Use dictionary to store computed values
- Check if value already computed before recursive call
- Time complexity: O(n), Space complexity: O(n)

Algorithm (Tabulation/Bottom-Up DP):
- Iteratively compute from 0 to n
- Store only last two values (space optimization)
- Time complexity: O(n), Space complexity: O(1)

Algorithm (Matrix Exponentation):
- Use fast doubling method for O(log n)
- Not implemented here for simplicity

Time Complexity Analysis:
- Naive: O(2^n) - exponential growth of recursive calls
- Memoization/Bottom-Up: O(n) - compute each value once
"""

def fibonacci_naive(n):
    """
    Calculate n-th Fibonacci number using naive recursion.
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: F(n)
        
    Time Complexity: O(2^n)
    Space Complexity: O(n) - recursion stack
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


def fibonacci_memoization(n, memo=None):
    """
    Calculate n-th Fibonacci number using memoization (top-down DP).
    
    Args:
        n (int): Non-negative integer
        memo (dict): Dictionary to store computed values (internal use)
        
    Returns:
        int: F(n)
        
    Time Complexity: O(n)
    Space Complexity: O(n) - memo dict + recursion stack
    """
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
    
    if n <= 0:
        result = 0
    elif n == 1:
        result = 1
    else:
        result = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    
    memo[n] = result
    return result


def fibonacci_iterative(n):
    """
    Calculate n-th Fibonacci number using iterative approach (bottom-up DP).
    Space-optimized version that only keeps last two values.
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: F(n)
        
    Time Complexity: O(n)
    Space Complexity: O(1) - only two variables
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1  # F(0), F(1)
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_fast_doubling(n):
    """
    Calculate n-th Fibonacci number using fast doubling method (O(log n)).
    
    Fast doubling uses these identities:
    - F(2k) = F(k) * [2*F(k+1) - F(k)]
    - F(2k+1) = F(k+1)^2 + F(k)^2
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: F(n)
        
    Time Complexity: O(log n)
    Space Complexity: O(log n) - recursion stack, or O(1) iterative
    """
    def _fib(n):
        if n == 0:
            return (0, 1)  # (F(k), F(k+1))
        
        a, b = _fib(n >> 1)  # compute F(k), F(k+1) where k = n//2
        c = a * (2 * b - a)  # F(2k)
        d = a * a + b * b    # F(2k+1)
        
        if n & 1:  # if n is odd
            return (d, c + d)  # (F(2k+1), F(2k+2))
        else:      # if n is even
            return (c, d)      # (F(2k), F(2k+1))
    
    return _fib(n)[0]


if __name__ == "__main__":
    test_values = [0, 1, 2, 5, 10, 15, 20]
    
    for n in test_values:
        naive = fibonacci_naive(n)
        memo = fibonacci_memoization(n)
        iter_result = fibonacci_iterative(n)
        fast = fibonacci_fast_doubling(n)
        
        print(f"F({n}): Naive={naive}, Memo={memo}, Iterative={iter_result}, Fast Doubling={fast}")
        
        # Verify all give same result (except naive which is too slow for large n)
        assert memo == iter_result == fast, f"Mismatch for F({n})"
    
    # Show naive works for small values but is impractical for large n
    print("\nNote: Naive recursion is O(2^n) and becomes impractical for n > 30")

