"""
Recursion - Printing increasing, decreasing, and decreasing-increasing
Session 2, 2 hours

Problem: Using recursion, print patterns of numbers.

1. Increasing: Print numbers from 1 to n
2. Decreasing: Print numbers from n to 1
3. Decreasing-Increasing: Print numbers from n to 1, then 1 to n

Algorithm:
- Increasing: Base case when n == 0, else print(n-1) then print(n)
  Actually, to print 1 to n: recursive call first, then print
- Decreasing: Base case when n == 0, else print(n) then recursive call
- Decreasing-Increasing: print from n down to 1, then from 1 up to n

Time Complexity: O(n) for each pattern
Space Complexity: O(n) - recursion stack depth
"""

def print_increasing(n):
    """Print numbers from 1 to n using recursion."""
    if n > 0:
        print_increasing(n - 1)
        print(n, end=' ')


def print_decreasing(n):
    """Print numbers from n to 1 using recursion."""
    if n > 0:
        print(n, end=' ')
        print_decreasing(n - 1)


def print_decreasing_increasing(n):
    """Print decreasing then increasing from n to 1 and back to n."""
    if n > 0:
        print_decreasing(n)
        print()
        print_increasing(n)


if __name__ == "__main__":
    n = 5
    print(f"Increasing (1 to {n}):")
    print_increasing(n)
    print()
    
    print(f"Decreasing ({n} to 1):")
    print_decreasing(n)
    print()
    
    print(f"Decreasing-Increasing ({n}):")
    print_decreasing_increasing(n)
    print()
