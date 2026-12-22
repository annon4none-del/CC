"""Dynamic Programming - Palindrome Partitioning"""
def partition(s):
    n = len(s)
    dp = [[] for _ in range(n + 1)]
    dp[n].append([])
    
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if s[i] == s[j] and (j - i <= 2 or dp[j + 1]):
                dp[i].append([s[i:j + 1]] + rest for rest in dp[j + 1])
    
    return dp[0]