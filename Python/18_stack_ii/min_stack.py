"""
Stack II - Min stack
Session 18, 2 hours

Problem: Design a stack that supports push, pop, top, and retrieving the minimum element 
in constant time.

Implement the MinStack class:
- MinStack() initializes the stack.
- void push(int val) pushes the element val onto the stack.
- void pop() removes the element on the top of the stack.
- int top() gets the top element of the stack.
- int getMin() retrieves the minimum element in the stack.

Each operation must be O(1) time complexity.

Algorithm (Two-stack approach - simple and clean):
- Use two stacks: one for all elements (data_stack), one for minimums (min_stack)
- When pushing val:
  - Push val onto data_stack
  - If min_stack is empty OR val <= min_stack.top(): also push val onto min_stack
  - Otherwise, push the current minimum again (min_stack.top()) to maintain current min
- When popping:
  - Pop from data_stack
  - Pop from min_stack (they should always have same size)
- top() returns data_stack.top()
- getMin() returns min_stack.top()

Time Complexity: O(1) for all operations
Space Complexity: O(n) - for both stacks (worst case O(n) if monotonically decreasing)

Algorithm (Single-stack with pair approach - more space efficient in some cases):
- Store pairs (value, current_minimum) in single stack
- When pushing val: 
  - current_min = val if stack empty else min(val, stack[-1].current_min)
  - Push (val, current_min)
- top() returns stack[-1].value
- getMin() returns stack[-1].current_min

Time Complexity: O(1) for all operations
Space Complexity: O(n) - for stack of pairs
"""

class MinStackTwoStack:
    """
    MinStack using two stacks approach.
    """
    
    def __init__(self):
        """Initialize two stacks."""
        self.data_stack = []  # Main stack for all elements
        self.min_stack = []   # Stack tracking minimums
    
    def push(self, val):
        """
        Push value onto stack.
        
        Args:
            val (int): Value to push
        """
        self.data_stack.append(val)
        
        # Push to min_stack if it's empty or new value is <= current min
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        # If new value > current min, we don't push to min_stack
        # (the current min remains the same, already on top of min_stack)
    
    def pop(self):
        """Remove top element from both stacks."""
        if self.data_stack:
            popped = self.data_stack.pop()
            if self.min_stack and popped == self.min_stack[-1]:
                self.min_stack.pop()
    
    def top(self):
        """Get top element."""
        if self.data_stack:
            return self.data_stack[-1]
        return None
    
    def getMin(self):
        """Get minimum element."""
        if self.min_stack:
            return self.min_stack[-1]
        return None


class MinStackPair:
    """
    MinStack using single stack with (value, current_min) pairs.
    """
    
    def __init__(self):
        """Initialize empty stack of pairs."""
        self.stack = []  # Each element is (value, current_minimum)
    
    def push(self, val):
        """
        Push value onto stack with current minimum tracking.
        
        Args:
            val (int): Value to push
        """
        if not self.stack:
            current_min = val
        else:
            current_min = min(val, self.stack[-1][1])
        self.stack.append((val, current_min))
    
    def pop(self):
        """Remove top element."""
        if self.stack:
            self.stack.pop()
    
    def top(self):
        """Get top value."""
        if self.stack:
            return self.stack[-1][0]
        return None
    
    def getMin(self):
        """Get minimum element."""
        if self.stack:
            return self.stack[-1][1]
        return None


if __name__ == "__main__":
    print("=== Testing MinStackTwoStack ===")
    min_stack = MinStackTwoStack()
    
    min_stack.push(-2)
    min_stack.push(0)
    min_stack.push(-3)
    
    print(f"getMin() after pushes: {min_stack.getMin()} (expected: -3)")
    assert min_stack.getMin() == -3
    
    min_stack.pop()
    
    print(f"top() after pop: {min_stack.top()} (expected: 0)")
    assert min_stack.top() == 0
    
    print(f"getMin() after pop: {min_stack.getMin()} (expected: -2)")
    assert min_stack.getMin() == -2
    
    print("\n=== Testing MinStackPair ===")
    min_stack2 = MinStackPair()
    
    min_stack2.push(-2)
    min_stack2.push(0)
    min_stack2.push(-3)
    
    print(f"getMin() after pushes: {min_stack2.getMin()} (expected: -3)")
    assert min_stack2.getMin() == -3
    
    min_stack2.pop()
    
    print(f"top() after pop: {min_stack2.top()} (expected: 0)")
    assert min_stack2.top() == 0
    
    print(f"getMin() after pop: {min_stack2.getMin()} (expected: -2)")
    assert min_stack2.getMin() == -2
    
    print("\nAll min stack tests passed!")
