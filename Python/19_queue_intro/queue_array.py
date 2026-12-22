"""Queue Introduction - Queue implementation using array"""
class QueueArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.array = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0
    
    def is_empty(self):
        return self.size == 0
    
    def is_full(self):
        return self.size == self.capacity
    
    def enqueue(self, item):
        if self.is_full():
            return False
        self.rear = (self.rear + 1) % self.capacity
        self.array[self.rear] = item
        self.size += 1
        return True
    
    def dequeue(self):
        if self.is_empty():
            return None
        item = self.array[self.front]
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item
    
    def front(self):
        if self.is_empty():
            return None
        return self.array[self.front]
    
    def rear(self):
        if self.is_empty():
            return None
        return self.array[self.rear]
    
    def size(self):
        return self.size