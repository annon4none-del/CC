"""
Stack II - Stock span problem
Session 18, 2 hours

Problem: The stock span problem is a financial problem where we have a series of n daily 
stock prices. The span of the stock's price on a given day, i, is the maximum number of 
consecutive days just before the current day, for which the stock price was less than or 
equal to the current day's price.

Example:
Input: prices = [100, 80, 60, 70, 60, 75, 85]
Output: spans = [1, 1, 1, 2, 1, 4, 6]

Explanation:
- Day 1 (price 100): span = 1 (just day 1, no previous days)
- Day 2 (price 80): span = 1 (80 < 100, only day 2)
- Day 3 (price 60): span = 1 (60 < 80, only day 3)
- Day 4 (price 70): span = 2 (70 > 60, so include day 3; 70 <= 80, stop)
- Day 5 (price 60): span = 1 (60 < 70, only day 5)
- Day 6 (price 75): span = 4 (75 > 60, include day 5; 75 > 70, include day 4; 
  75 > 80? No, stop. So include days 5, 4, 3 = 3 days + current = 4)
- Day 7 (price 85): span = 6 (85 > 75, include day 6; 85 > 80, include day 2; 
  85 > 60? Already counted; 85 > 100? No, stop. Include days 6, 5, 4, 3, 2, 1 = 6 days)

Algorithm (Using Stack - O(n) approach):
- Initialize empty stack and result array
- Iterate through each day i with price prices[i]:
  - While stack is not empty and prices[stack.top()] <= prices[i]:
    - Pop from stack (these days are "covered" by current day's higher price)
  - If stack is empty: span = i + 1 (all previous days have lower price)
  - Else: span = i - stack.top() (distance from previous higher price)
  - Push current index i onto stack
  - Store span in result array

Time Complexity: O(n) - each day pushed and popped at most once
Space Complexity: O(n) - for stack and result array

Key Insight:
- The stack maintains indices of days with prices in decreasing order
- When we encounter a higher price, we can "skip over" all days with lower or equal prices
- The span is the distance from the current day to the previous day with a higher price
- This is similar to the "next greater element" problem but looking backward

Alternative (Brute Force - O(n^2)):
- For each day, look backward until finding a price > current price
- Time Complexity: O(n^2), Space: O(n) for result
"""

def stock_span(prices):
    """
    Calculate stock span for each day.
    
    Args:
        prices (list): List of daily stock prices
        
    Returns:
        list: Span for each day (maximum consecutive days with price <= current)
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for stack and result
    """
    n = len(prices)
    if n == 0:
        return []
    
    spans = [0] * n
    stack = []  # Will store indices of days with prices in decreasing order
    
    for i in range(n):
        # Pop indices while price at that index <= current price
        # These days are "covered" and included in current span
        while stack and prices[stack[-1]] <= prices[i]:
            stack.pop()
        
        # Calculate span
        if not stack:
            # No previous day with higher price, span includes all days up to i
            spans[i] = i + 1
        else:
            # Previous higher price is at stack.top(), span is distance from it
            spans[i] = i - stack[-1]
        
        # Push current day index onto stack
        stack.append(i)
    
    return spans


def stock_span_brute(prices):
    """
    Calculate stock span using brute force O(n^2) approach.
    
    Args:
        prices (list): List of daily stock prices
        
    Returns:
        list: Span for each day
        
    Time Complexity: O(n^2)
    Space Complexity: O(n) - for result
    """
    n = len(prices)
    if n == 0:
        return []
    
    spans = [0] * n
    
    for i in range(n):
        # Look backward until finding a price > current
        span = 0
        for j in range(i - 1, -1, -1):
            if prices[j] <= prices[i]:
                span += 1
            else:
                break  # Found a higher price, stop
        spans[i] = span
    
    return spans


if __name__ == "__main__":
    test_prices = [
        [100, 80, 60, 70, 60, 75, 85],
        [10, 4, 5, 90, 120, 80],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [1],
        [],
    ]
    
    for prices in test_prices:
        optimal = stock_span(prices)
        brute = stock_span_brute(prices) if prices else []
        
        print(f"Prices: {prices}")
        print(f"  Optimal (stack): {optimal}")
        print(f"  Brute force: {brute}")
        assert optimal == brute, f"Mismatch for {prices}"
    
    print("\nAll stock span tests passed!")
