"""
Strings II - Longest prefix suffix (LPS)
Session 12, 2 hours

Problem: Given a pattern string, compute the Longest Proper Prefix which is also 
a Suffix (LPS) for every prefix of the pattern.
This is used in the KMP (Knuth-Morris-Pratt) string matching algorithm.

A "proper prefix" means prefix that is not equal to the whole string.
A "suffix" means ending part of the string.

For example, for pattern "ABABAC":
- LPS[0] = 0 (single character, no proper prefix/suffix)
- LPS[1] = 0 ("AB" - prefixes: "A", suffixes: "B", no match)
- LPS[2] = 1 ("ABA" - prefixes: "A", "AB"; suffixes: "A", "BA"; longest match: "A")
- LPS[3] = 2 ("ABAB" - prefixes: "A", "AB", "ABA"; suffixes: "B", "AB", "BAB"; longest match: "AB")
- LPS[4] = 3 ("ABABA" - longest match: "ABA")
- LPS[5] = 3 ("ABABAC" - longest proper prefix/suffix: "ABA")

Algorithm (Two-pointer):
- Initialize lps array of same length as pattern, filled with 0
- Use length variable to track the current longest prefix suffix length
- Iterate through pattern starting from index 1
- If pattern[i] == pattern[length]: increment length, set lps[i] = length, i++
- Else: if length != 0, set length = lps[length-1] (fall back)
- Else: lps[i] = 0, i++

Time Complexity: O(n) - single pass through pattern
Space Complexity: O(n) - lps array
"""

def compute_lps(pattern):
    """
    Compute LPS array for KMP algorithm.
    
    Args:
        pattern (str): Pattern string
        
    Returns:
        list: LPS array where lps[i] = longest proper prefix which is also suffix for pattern[0..i]
        
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    n = len(pattern)
    if n == 0:
        return []
    
    lps = [0] * n  # Initialize LPS array with 0s
    length = 0  # Length of the previous longest prefix suffix
    i = 1  # Start from second character
    
    while i < n:
        if pattern[i] == pattern[length]:
            # Extend the previous LPS
            length += 1
            lps[i] = length
            i += 1
        else:
            # This is tricky. Consider the pattern "AAAA"
            # When length != 0, we do not increment i here. We need to 
            # compare pattern[i] with pattern[length-1] using the already 
            # computed LPS value
            if length != 0:
                length = lps[length - 1]
                # Do NOT increment i here, we need to re-compare
            else:
                # length == 0, there is no prefix suffix for this position
                lps[i] = 0
                i += 1
    
    return lps


def kmp_search(text, pattern):
    """
    KMP string matching algorithm using LPS array.
    Find the first occurrence of pattern in text.
    
    Args:
        text (str): Text to search in
        pattern (str): Pattern to search for
        
    Returns:
        int: Index of first occurrence of pattern in text, or -1 if not found
        
    Time Complexity: O(n + m) where n = len(text), m = len(pattern)
    Space Complexity: O(m) - for LPS array
    """
    if not pattern:
        return 0
    if not text:
        return -1
    
    lps = compute_lps(pattern)
    n = len(text)
    m = len(pattern)
    
    i = 0  # Index for text
    j = 0  # Index for pattern
    
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        
        if j == m:
            # Pattern found at index i - j
            return i - j
        
        elif i < n and pattern[j] != text[i]:
            # Mismatch after j matches
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    
    return -1


if __name__ == "__main__":
    # Test LPS computation
    test_patterns = [
        "ABABAC",
        "AAAA",
        "ABCDE",
        "AAACAAAA",
        "",
        "a",
        "aa",
    ]
    
    for pattern in test_patterns:
        lps = compute_lps(pattern)
        print(f"Pattern: '{pattern}' -> LPS: {lps}")
    
    # Test KMP search
    print("\nKMP Search tests:")
    kmp_tests = [
        ("hello", "ll", 2),
        ("aaaaa", "aaa", 0),  # first occurrence
        ("abxabcabcaby", "abcaby", 6),
        ("abc", "d", -1),
        ("", "a", -1),
    ]
    
    for text, pattern, expected in kmp_tests:
        result = kmp_search(text, pattern)
        print(f"kmp_search('{text}', '{pattern}') = {result} (expected: {expected})")
        assert result == expected, f"KMP mismatch for '{text}', '{pattern}'"
    
    print("\nAll LPS and KMP tests passed!")
