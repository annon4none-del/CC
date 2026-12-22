"""
Strings II - Minimum repeat to make substring
Session 12, 2 hours

Problem: Given two strings str1 and str2, find the minimum number of times str1 
has to be repeated such that str2 becomes a substring of the repeated str1.
If it's impossible, return -1.

Example 1:
Input: str1 = "abcd", str2 = "cdabcdab"
Output: 3
Explanation: Repeating str1 3 times gives "abcdabcdabcd", and str2 is a substring.
str2 is "cdabcdab".

Example 2:
Input: str1 = "a", str2 = "a"
Output: 1

Example 3:
Input: str1 = "a", str2 = "aa"
Output: 2

Example 4 (impossible):
Input: str1 = "abc", str2 = "wxyz"
Output: -1

Algorithm (Key Insight):
- The repeated str1 must contain all characters of str2
- If str2 contains a character not in str1, it's impossible
- The maximum number of repetitions needed is: 
  ceil(len(str2) / len(str1)) + 1
  Why +1? Because the match could start near the end of str1 and wrap around
- Check k = ceil(len(str2)/len(str1)) and k+1 repetitions

Time Complexity: O((k+1) * n) where k = repetitions, n = string lengths
Space Complexity: O(k * m) - for the repeated string

Key Insight:
- If str2 can be formed from str1 repetitions, it will be found within 
  ceil(len(str2)/len(str1)) + 1 repetitions
- This is because the starting position of the match in str1 can be at any 
  position, and we might need one extra repetition to cover the wrap-around
"""

def min_repeat(str1, str2):
    """
    Find minimum number of times str1 must be repeated so that str2 is a substring.
    
    Args:
        str1 (str): The base string to repeat
        str2 (str): The target substring to find
        
    Returns:
        int: Minimum number of repetitions, or -1 if impossible
        
    Time Complexity: O((k+1) * n) where k = ceil(len(str2)/len(str1))
    Space Complexity: O(k * m) - for repeated string
    
    Example:
        >>> min_repeat("abcd", "cdabcdab")
        3
    """
    if not str1:
        return -1 if str2 else 0
    if not str2:
        return 0
    
    # Quick check: if str2 contains characters not in str1, impossible
    # Using set for efficiency (handles Unicode properly)
    set1 = set(str1)
    set2 = set(str2)
    if not set2.issubset(set1):
        return -1
    
    # Calculate minimum repetitions needed
    # We need at least enough repetitions to cover len(str2)
    min_k = -(-len(str2) // len(str1))  # Equivalent to ceil(len(str2)/len(str1))
    
    # Check min_k and min_k + 1 repetitions
    # The +1 accounts for the possibility that the match starts near the end of str1
    for k in [min_k, min_k + 1]:
        repeated = str1 * k
        if str2 in repeated:
            return k
    
    return -1


if __name__ == "__main__":
    test_cases = [
        ("abcd", "cdabcdab", 3),
        ("a", "a", 1),
        ("a", "aa", 2),
        ("a", "aaa", 3),
        ("abc", "wxyz", -1),  # Impossible
        ("ab", "ab", 1),
        ("ab", "aba", 2),  # "abab" contains "aba"
        ("abc", "cabcabca", 3),  # Test wrap-around
    ]
    
    for str1, str2, expected in test_cases:
        result = min_repeat(str1, str2)
        print(f"min_repeat('{str1}', '{str2}') = {result} (expected: {expected})")
        assert result == expected, f"Mismatch for '{str1}', '{str2}'"
    
    print("\nAll minimum repeat tests passed!")
