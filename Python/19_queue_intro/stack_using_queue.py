"""Queue Introduction - Stack using queue"""
class StackUsingTwoQueues:
    def __init__(self):
        self.queue1 = []  # Main queue for push/pop
        self.queue2 = []  # Auxiliary queue
    
    def push(self, x):
        self.queue1.append(x)
    
    def pop(self):
        if not self.queue1:
            return None
        # Move all elements except last from queue1 to queue2
        while len(self.queue1) > 1:
            self.queue2.append(self.queue1.pop(0))
        # The last element in queue1 is the stack top
        result = self.queue1.pop(0)
        # Swap queue1 and queue2
        self.queue1, self.queue2 = self.queue2, self.queue1
        return result
    
    def top(self):
        if not self.queue1:
            return None
        # Move all except last to queue2, get last, then restore
        while len(self.queue1) > 1:
            self.queue2.append(self.queue1.pop(0))
        result = self.queue1[0]
        # Move the last element to queue2
        self.queue2.append(self.queue1.pop(0))
        # Swap
        self.queue1, self.queue2 = self.queue2, self.queue1
        return result
    
    def is_empty(self):
        return not self.queue1
    
    def size(self):
        return len(self.queue1)
PYEOF"