"""
Strings I - Isomorphic String
Session 11, 2 hours

Problem: Given two strings s and t, determine if they are isomorphic.
Two strings are isomorphic if the characters in s can be replaced to get t.
All occurrences of a character must be replaced with another character while 
preserving the order of characters. No two characters may map to the same character, 
but a character may map to itself.

Example:
Input: s = "egg", t = "add"
Output: true

Input: s = "foo", t = "bar"
Output: false

Input: s = "paper", t = "title"
Output: true

Algorithm (Two Hash Maps - Bi-directional Mapping):
- Use two dictionaries: s_to_t and t_to_s
- Iterate through both strings simultaneously
- For each character pair (sc, tc):
  - If sc is already in s_to_t, check that s_to_t[sc] == tc
  - If tc is already in t_to_s, check that t_to_s[tc] == sc
  - Otherwise, add sc -> tc and tc -> sc mappings
- If any inconsistency found, return False

Time Complexity: O(n) - single pass through strings
Space Complexity: O(k) - where k is character set size (at most O(n))
"""

def is_isomorphic(s, t):
    """
    Check if two strings are isomorphic.
    
    Args:
        s (str): First string
        t (str): Second string
        
    Returns:
        bool: True if strings are isomorphic, False otherwise
        
    Time Complexity: O(n) where n = len(s) = len(t)
    Space Complexity: O(k) - character mapping dictionaries
    
    Raises:
        ValueError: If strings have different lengths
    """
    if len(s) != len(t):
        raise ValueError("Strings must have the same length")
    
    s_to_t = {}  # Maps characters from s to t
    t_to_s = {}  # Maps characters from t to s (ensures bijection)
    
    for sc, tc in zip(s, t):
        # Check mapping from s to t
        if sc in s_to_t:
            if s_to_t[sc] != tc:
                return False
        else:
            s_to_t[sc] = tc
        
        # Check mapping from t to s (reverse direction)
        if tc in t_to_s:
            if t_to_s[tc] != sc:
                return False
        else:
            t_to_s[tc] = sc
    
    return True


def is_isomorphic_simple(s, t):
    """
    Check isomorphism using Python's zip and set (compact version).
    
    Args:
        s (str): First string
        t (str): Second string
        
    Returns:
        bool: True if strings are isomorphic
        
    Time Complexity: O(n)
    Space Complexity: O(k)
    
    Key insight: s and t are isomorphic iff:
    - zip(s, t) produces the same pairing as zip(t, s) when considering uniqueness
    """
    if len(s) != len(t):
        return False
    
    # Each character in s maps to exactly one character in t, and vice versa
    # This is equivalent to: len(set(zip(s, t))) == len(set(s)) == len(set(t))
    # But we need bidirectional mapping, so:
    return len(set(zip(s, t))) == len(set(s)) == len(set(t))


if __name__ == "__main__":
    test_cases = [
        ("egg", "add", True),
        ("foo", "bar", False),
        ("paper", "title", True),
        ("badc", "baba", False),
        ("", "", True),
        ("a", "a", True),
        ("abc", "def", True),
        ("aab", "xxy", True),
    ]
    
    for s, t, expected in test_cases:
        result1 = is_isomorphic(s, t)
        result2 = is_isomorphic_simple(s, t)
        print(f"is_isomorphic('{s}', '{t}') = {result1} (expected: {expected})")
        assert result1 == expected, f"Mismatch for {s}, {t}"
        assert result2 == expected, f"Simple mismatch for {s}, {t}"

    print("\nAll isomorphic string tests passed!")
