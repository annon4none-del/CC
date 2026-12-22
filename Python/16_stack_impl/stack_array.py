"""
Stack Implementation - Stack Implementation using Array
Session 16, 2 hours

Problem: Implement a stack data structure using an array.
Support the following operations:
- push: Add an element to the top of the stack
- pop: Remove and return the top element
- peek/top: Return the top element without removing it
- isEmpty: Check if the stack is empty
- size: Get the number of elements in the stack

Array-based implementation:
- Use a list/array to store stack elements
- Use a top pointer/index to track the top of the stack
- Initialize with fixed capacity or dynamic resizing

Time Complexity: O(1) for all operations (amortized O(1) for push with dynamic resizing)
Space Complexity: O(n) - for storing n elements
"""

class StackArray:
    """
    Stack implementation using a fixed-size array.
    """
    
    def __init__(self, capacity):
        """
        Initialize stack with given capacity.
        
        Args:
            capacity (int): Maximum number of elements the stack can hold
        """
        self.capacity = capacity
        self.array = [None] * capacity
        self.top = -1  # Index of top element, -1 means empty
    
    def is_empty(self):
        """Check if stack is empty."""
        return self.top == -1
    
    def is_full(self):
        """Check if stack is full."""
        return self.top == self.capacity - 1
    
    def push(self, item):
        """
        Push an item onto the stack.
        
        Args:
            item: Item to push
            
        Returns:
            bool: True if push successful, False if stack is full
            
        Time Complexity: O(1)
        """
        if self.is_full():
            return False  # Stack overflow
        self.top += 1
        self.array[self.top] = item
        return True
    
    def pop(self):
        """
        Pop the top item from the stack.
        
        Returns:
            The top item, or None if stack is empty
            
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None  # Stack underflow
        item = self.array[self.top]
        self.top -= 1
        return item
    
    def peek(self):
        """
        Return the top item without removing it.
        
        Returns:
            The top item, or None if stack is empty
            
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        return self.array[self.top]
    
    def size(self):
        """
        Get the number of elements in the stack.
        
        Returns:
            int: Number of elements
            
        Time Complexity: O(1)
        """
        return self.top + 1


class DynamicStack:
    """
    Stack implementation using a dynamically resizing array.
    Automatically grows when full, shrinks when mostly empty.
    """
    
    def __init__(self):
        """Initialize empty dynamic stack."""
        self.capacity = 2  # Initial capacity
        self.array = [None] * self.capacity
        self.top = -1
    
    def _resize(self, new_capacity):
        """Resize the internal array."""
        new_array = [None] * new_capacity
        for i in range(self.top + 1):
            new_array[i] = self.array[i]
        self.array = new_array
        self.capacity = new_capacity
    
    def is_empty(self):
        """Check if stack is empty."""
        return self.top == -1
    
    def push(self, item):
        """Push item onto stack (with auto-resizing)."""
        if self.top == self.capacity - 1:
            # Double the capacity
            self._resize(self.capacity * 2)
        self.top += 1
        self.array[self.top] = item
    
    def pop(self):
        """Pop item from stack."""
        if self.is_empty():
            return None
        item = self.array[self.top]
        self.top -= 1
        # Optional: shrink if usage is very low
        if self.capacity > 2 and self.top < self.capacity // 4:
            self._resize(self.capacity // 2)
        return item
    
    def peek(self):
        """Return top item without removing."""
        if self.is_empty():
            return None
        return self.array[self.top]
    
    def size(self):
        """Get stack size."""
        return self.top + 1


if __name__ == "__main__":
    print("=== Testing StackArray (fixed capacity) ===")
    stack = StackArray(5)
    
    print(f"Is empty: {stack.is_empty()} (expected: True)")
    assert stack.is_empty()
    
    print(f"Push 1: {stack.push(1)}")
    print(f"Push 2: {stack.push(2)}")
    print(f"Push 3: {stack.push(3)}")
    print(f"Size: {stack.size()} (expected: 3)")
    assert stack.size() == 3
    
    print(f"Peek: {stack.peek()} (expected: 3)")
    assert stack.peek() == 3
    
    print(f"Pop: {stack.pop()} (expected: 3)")
    assert stack.pop() == 3
    
    print(f"Size after pop: {stack.size()} (expected: 2)")
    assert stack.size() == 2
    
    print(f"Is empty: {stack.is_empty()} (expected: False)")
    assert not stack.is_empty()
    
    print("\n=== Testing DynamicStack ===")
    dyn_stack = DynamicStack()
    
    print(f"Is empty: {dyn_stack.is_empty()} (expected: True)")
    assert dyn_stack.is_empty()
    
    # Push more than initial capacity (2)
    for i in range(5):
        dyn_stack.push(i)
    
    print(f"Size after 5 pushes: {dyn_stack.size()} (expected: 5)")
    assert dyn_stack.size() == 5
    
    print(f"Pop all:")
    for i in range(4, -1, -1):
        val = dyn_stack.pop()
        print(f"  Popped: {val} (expected: {i})")
        assert val == i
    
    print(f"Is empty after all pops: {dyn_stack.is_empty()} (expected: True)")
    assert dyn_stack.is_empty()
    
    print("\nAll stack implementation tests passed!")
