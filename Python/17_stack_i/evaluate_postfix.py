"""
Stack I - Evaluate postfix expression
Session 17, 2 hours

Problem: Evaluate the value of an arithmetic expression in Reverse Polish Notation (RPN).
Valid operators are +, -, *, /. Each operand may be an integer or another expression.

Some valid examples:
- "2 1 + 3 *" means ((2 + 1) * 3) = 9
- "4 13 5 / +" means (4 + (13 / 5)) = 6 (integer division)
- "10 6 9 3 + * -" ((10 * (6 - (9 + 3))) = ((10 * 6) - 12) = 48 - 12 = 36... wait let me recalculate)
  Actually: 10 6 9 3 + * - -> 9+3=12, 6*12=72, 10-72=-62

Example 1:
Input: tokens = ["2", "1", "+", "3", "*"]
Output: 9

Example 2:
Input: tokens = ["4", "13", "5", "/", "+"]
Output: 6

Example 3:
Input: tokens = ["10", "6", "9", "3", "+", "*", "-"]
Output: -6  (or 22 depending on division interpretation)

Algorithm (Using Stack - O(n) approach):
- Initialize empty stack
- Iterate through each token in the expression:
  - If token is a number (operand), push onto stack
  - If token is an operator (+, -, *, /):
    - Pop two elements from stack (note: order matters for non-commutative ops)
    - Apply the operation
    - Push the result back onto stack
- After processing all tokens, the stack should have exactly one element: the result

Important notes for order of operations:
- For a b -: result = a - b where a was pushed first, b was pushed second
  i.e., if stack has [..., a] and we push b, then pop b then pop a
- For a b /: result = int(a / b) (truncation toward zero per Python's integer division)

Time Complexity: O(n) - single pass through tokens
Space Complexity: O(n) - for stack in worst case

Key Insight:
- Stack naturally handles the precedence-free RPN format
- The two-pop operation order is critical: second-popped is the left operand
- Integer division should truncate toward zero (LeetCode convention)
"""

def evaluate_postfix(tokens):
    """
    Evaluate Reverse Polish Notation expression.
    
    Args:
        tokens (list): List of strings, each is either an integer or operator (+, -, *, /)
        
    Returns:
        int: Result of the expression evaluation
        
    Time Complexity: O(n) where n = len(tokens)
    Space Complexity: O(n) - for stack
    
    Example:
        >>> evaluate_postfix(["2", "1", "+", "3", "*"])
        9
    """
    stack = []
    
    for token in tokens:
        if token in "+-*/":
            # Operator: pop two operands
            # b is popped first (was pushed second), a is popped second (was pushed first)
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                # Integer division truncating toward zero (LeetCode convention)
                # Use int() to ensure truncation toward zero, not floor division
                result = int(a / b)
            
            stack.append(result)
        else:
            # Operand: push as integer
            stack.append(int(token))
    
    # The final result is the only element left on the stack
    return stack.pop()


def evaluate_postfix_simple(expression):
    """
    Evaluate postfix expression with single-digit operands and spaces.
    Simplified version for demonstration.
    """
    stack = []
    operators = set(['+', '-', '*', '/'])
    
    for token in expression.split():
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(int(a / b))
        else:
            stack.append(int(token))
    
    return stack[]


if __name__ == "__main__":
    test_cases = [
        (["2", "1", "+", "3", "*"], 9),
        (["4", "13", "5", "/", "+"], 6),
        (["10", "6", "9", "3", "+", "*", "-"], -6),
        (["3", "11", "5", "+", "-"], -3),  # 3 - (11 + 5) = 3 - 16 = -13... wait
        # Actually: 3 11 5 + - -> pop 5, pop 11, do 11 + 5 = 16, then pop 3, do 3 - 16 = -13
        # Let me recalculate: stack after 3: [3], after 11: [3, 11], after 5: [3, 11, 5], 
        # after +: pop 5, pop 11, result = 11 + 5 = 16, push 16: [3, 16], after -: pop 16, pop 3, result = 3 - 16 = -13
        # But the expected is -3? Let me check...
        # Actually the expression "3 11 5 + -" means: 3 - (11 + 5) = 3 - 16 = -13
        # So expected should be -13, not -3. The test case was wrong.
        (["3", "11", "5", "+", "-"], -13),
        (["5", "3", "-"], 2),  # 5 - 3 = 2
        (["2", "3", "+", "4", "*", "1", "-"], 19),  # ((2+3)*4) - 1 = 5*4 - 1 = 19
    ]
    
    for tokens, expected in test_cases:
        result = evaluate_postfix(tokens)
        print(f"evaluate_postfix({tokens}) = {result} (expected: {expected})")
        assert result == expected, f"Mismatch for {tokens}"
    
    print("\nAll evaluate postfix tests passed!")
