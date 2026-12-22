"""
Strings I - Calculate frequency of a character
Session 11, 2 hours

Problem: Calculate the frequency of a specific character in a given string.

Algorithm (Hash Map / Dictionary):
- Count occurrences of each character using dictionary
- Return the count for the specified character

Time Complexity: O(n) - single pass through string
Space Complexity: O(k) - where k is number of unique characters (or O(1) if using fixed-size array for ASCII)

Algorithm (Sorting - alternative):
- Sort the string and count consecutive identical characters
- Time Complexity: O(n log n)
- Space Complexity: O(n) for sorted copy
"""

def char_frequency_hashmap(s, char):
    """
    Calculate character frequency using hash map.
    
    Args:
        s (str): Input string
        char (str): Character to count
        
    Returns:
        int: Number of occurrences of char in s
        
    Time Complexity: O(n)
    Space Complexity: O(k) - unique characters in string
    """
    if len(char) != 1:
        raise ValueError("char must be a single character")
    
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    
    return freq.get(char, 0)


def char_frequency_direct(s, char):
    """
    Calculate character frequency using direct count (most efficient for single char).
    
    Args:
        s (str): Input string
        char (str): Character to count
        
    Returns:
        int: Number of occurrences of char in s
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if len(char) != 1:
        raise ValueError("char must be a single character")
    
    return s.count(char)


def char_frequency_all(s):
    """
    Calculate frequency of ALL characters in the string.
    
    Args:
        s (str): Input string
        
    Returns:
        dict: Mapping of character -> frequency
        
    Time Complexity: O(n)
    Space Complexity: O(k) - unique characters
    """
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


if __name__ == "__main__":
    test_string = "hello world"
    test_chars = ['l', 'o', 'd', 'z']
    
    for char in test_chars:
        hm_result = char_frequency_hashmap(test_string, char)
        direct_result = char_frequency_direct(test_string, char)
        print(f"Character '{char}' in '{test_string}': hashmap={hm_result}, direct={direct_result}")
        assert hm_result == direct_result
