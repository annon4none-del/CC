"""
Stack I - Valid parentheses
Session 17, 2 hours

Problem: Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

Example 1:
Input: s = "()"
Output: true

Example 2:
Input: s = "()[]{}"
Output: true

Example 3:
Input: s = "(]"
Output: false

Example 4:
Input: s = "([)]"
Output: false

Example 5:
Input: s = "{[]}"
Output: true

Algorithm (Using Stack - O(n) approach):
- Initialize empty stack
- Define mapping of closing brackets to their corresponding opening brackets
- Iterate through each character in the string:
  - If character is an opening bracket, push onto stack
  - If character is a closing bracket:
    - If stack is empty, return False (no matching open bracket)
    - Pop from stack and check if it matches the corresponding opening bracket
    - If not matching, return False
- After processing all characters, if stack is not empty, return False (unclosed brackets)
- Otherwise, return True

Time Complexity: O(n) - single pass through string
Space Complexity: O(n) - for stack in worst case (all opening brackets)

Key Insight:
- The stack ensures proper nesting order
- Last opened bracket must be closed first (LIFO - Last In First Out)
- The mapping allows easy matching of closing brackets to their types
"""

def is_valid_parentheses(s):
    """
    Check if string of parentheses is valid.
    
    Args:
        s (str): String containing only bracket characters
        
    Returns:
        bool: True if string is valid, False otherwise
        
    Time Complexity: O(n)
    Space Complexity: O(n) - for stack
    """
    # Mapping of closing brackets to opening brackets
    bracket_map = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    
    # Set of opening brackets for quick check
    opening_brackets = set(bracket_map.values())
    
    stack = []
    
    for char in s:
        if char in opening_brackets:
            # Opening bracket: push onto stack
            stack.append(char)
        elif char in bracket_map:
            # Closing bracket: check for matching opening bracket
            if not stack or stack.pop() != bracket_map[char]:
                return False
        else:
            # Invalid character (should not happen per problem statement)
            return False
    
    # Stack should be empty if all brackets were properly closed
    return len(stack) == 0


def is_valid_parentheses_one_liner(s):
    """
    Check validity using stack with one-liner approach.
    Less readable but demonstrates the pattern.
    """
    stack = []
    mapping = {")": "(", "]": "[", "}": "{"}
    
    for char in s:
        if char in mapping:
            top_element = stack.pop() if stack else '#'
            if mapping[char] != top_element:
                return False
        else:
            stack.append(char)
    
    return not stack


if __name__ == "__main__":
    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("(", False),
        (")", False),
        ("", True),
        ("{[()]}", True),
        ("{[(])}", False),
       ("([{}])", True),
    ]
    
    for s, expected in test_cases:
        result1 = is_valid_parentheses(s)
        result2 = is_valid_parentheses_one_liner(s)
        print(f"is_valid_parentheses('{s}') = {result1} (expected: {expected})")
        assert result1 == expected, f"Mismatch for {s}"
        assert result2 == expected, f"One-liner mismatch for {s}"
    
    print("\nAll valid parentheses tests passed!")
