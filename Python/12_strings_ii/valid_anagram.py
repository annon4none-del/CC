"""
Strings II - Valid Anagram
Session 12, 2 hours

Problem: Given two strings s and t, return true if t is an anagram of s, and false otherwise.
An Anagram is a word formed by rearranging the letters of another.

Example:
Input: s = "anagram", t = "nagaram"
Output: true

Input: s = "rat", t = "car"
Output: false

Algorithm (Hash Map / Frequency Count):
- Count frequency of each character in s
- Decrement frequency for each character in t
- If all frequencies are 0 at the end, it's an anagram

Time Complexity: O(n) - single pass through both strings
Space Complexity: O(k) - character set size (O(1) for fixed alphabet, O(n) for general)

Algorithm (Sorting - alternative):
- Sort both strings and compare
- Time Complexity: O(n log n)
- Space Complexity: O(n) for sorted copies
"""

def is_anagram_hashmap(s, t):
    """
    Check if t is an anagram of s using hash map.
    
    Args:
        s (str): First string
        t (str): Second string
        
    Returns:
        bool: True if t is an anagram of s
        
    Time Complexity: O(n)
    Space Complexity: O(k) - character frequencies
    """
    if len(s) != len(t):
        return False
    
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    
    for ch in t:
        if ch not in freq:
            return False
        freq[ch] -= 1
        if freq[ch] == 0:
            del freq[ch]
    
    return len(freq) == 0


def is_anagram_sort(s, t):
    """
    Check if t is an anagram of s using sorting.
    
    Args:
        s (str): First string
        t (str): Second string
        
    Returns:
        bool: True if t is an anagram of s
        
    Time Complexity: O(n log n)
    Space Complexity: O(n) - for sorted copies
    """
    if len(s) != len(t):
        return False
    
    return sorted(s) == sorted(t)


if __name__ == "__main__":
    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("", "", True),
        ("a", "a", True),
        ("aa", "aa", True),
        ("aab", "abb", False),
        ("abc", "bca", True),
    ]
    
    for s, t, expected in test_cases:
        hashmap_result = is_anagram_hashmap(s, t)
        sort_result = is_anagram_sort(s, t)
        print(f"is_anagram('{s}', '{t}') hashmap: {hashmap_result}, sort: {sort_result} (expected: {expected})")
        assert hashmap_result == expected, f"Hashmap mismatch for {s}, {t}"
        assert sort_result == expected, f"Sort mismatch for {s}, {t}"

    print("\nAll valid anagram tests passed!")
