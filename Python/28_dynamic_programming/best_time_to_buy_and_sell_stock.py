"""Dynamic Programming - Best Time to Buy and Sell Stock"""
def max_profit(prices):
    if not prices:
        return 0
    
    min_price = prices[0]
    max_profit = 0
    
    for price in prices[1:]:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)
    
    return max_profit

def max_profit_two_transactions(prices):
    if not prices:
        return 0
    
    n = len(prices)
    left_profits = [0] * n
    right_profits = [0] * n
    
    # Left to right: max profit with one transaction up to day i
    min_price = prices[0]
    for i in range(1, n):
        min_price = min(min_price, prices[i])
        left_profits[i] = max(left_profits[i - 1], prices[i] - min_price)
    
    # Right to left: max profit with one transaction from day i to end
    max_price = prices[-1]
    for i in range(n - 2, -1, -1):
        max_price = max(max_price, prices[i])
        right_profits[i] = max(right_profits[i + 1], max_price - prices[i])
    
    # Max profit with two transactions
    max_profit = 0
    for i in range(n):
        max_profit = max(max_profit, left_profits[i] + right_profits[i])
    
    return max_profit