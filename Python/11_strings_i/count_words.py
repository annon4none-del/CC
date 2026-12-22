"""
Strings I - Count number of words in a string
Session 11, 2 hours

Problem: Count the number of words in a given string.
Words are separated by one or more spaces. Leading/trailing spaces should be ignored.

Algorithm (Split and Count):
- Use Python's split() which handles multiple spaces automatically
- Return the length of the resulting list
- Or implement manually for educational purposes

Manual Implementation:
- Strip leading/trailing spaces
- Iterate through characters, count transitions from space to non-space
- Each transition indicates a new word

Time Complexity: O(n) - single pass through string
Space Complexity: O(1) - manual, or O(n) for split()
"""

def count_words_split(s):
    """
    Count words using Python's split() method.
    
    Args:
        s (str): Input string
        
    Returns:
        int: Number of words
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for split result list
    """
    # split() without arguments splits on any whitespace and ignores leading/trailing
    words = s.split()
    return len(words)


def count_words_manual(s):
    """
    Count words manually without using split().
    
    Args:
        s (str): Input string
        
    Returns:
        int: Number of words
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    # Strip leading/trailing spaces manually
    start = 0
    end = len(s) - 1
    
    # Skip leading spaces
    while start <= end and s[start] == ' ':
        start += 1
    
    # Skip trailing spaces
    while end >= start and s[end] == ' ':
        end -= 1
    
    if start > end:
        return 0  # String is empty or only spaces
    
    # Count words by tracking transitions from space to non-space
    word_count = 0
    in_word = False
    
    for i in range(start, end + 1):
        if s[i] != ' ':
            if not in_word:
                # Transition from space to non-space = new word
                word_count += 1
                in_word = True
        else:
            in_word = False
    
    return word_count


if __name__ == "__main__":
    test_strings = [
        "Hello World",
        "  Hello   World  ",
        "one",
        "  ",
        "",
        "The quick brown fox jumps over the lazy dog",
        "Multiple   spaces    between   words",
    ]
    
    for s in test_strings:
        split_result = count_words_split(s)
        manual_result = count_words_manual(s)
        print(f"String: '{s}' -> split: {split_result}, manual: {manual_result}")
        assert split_result == manual_result, f"Mismatch for: '{s}'"
