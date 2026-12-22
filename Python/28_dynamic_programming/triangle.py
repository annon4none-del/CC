"""Dynamic Programming - Triangle"""
def minimum_total(triangle):
    if not triangle:
        return 0
    
    # Start from the second to last row and move upwards
    dp = triangle[-1][:]
    
    for row in range(len(triangle) - 2, -1, -1):
        for col in range(row + 1):
            dp[col] = min(dp[col], dp[col + 1]) + triangle[row][col]
    
    return dp[0]