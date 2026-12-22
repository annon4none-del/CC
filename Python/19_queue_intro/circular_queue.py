"""Queue Introduction - Implement circular queue"""
class CircularQueue:
    def __init__(self, k):
        self.k = k
        self.queue = [None] * k
        self.head = 0
        self.tail = -1
        self.size = 0
    
    def enQueue(self, value):
        if self.isFull():
            return False
        self.tail = (self.tail + 1) % self.k
        self.queue[self.tail] = value
        self.size += 1
        return True
    
    def deQueue(self):
        if self.isEmpty():
            return None
        val = self.queue[self.head]
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return val
    
    def Front(self):
        if self.isEmpty():
            return -1
        return self.queue[self.head]
    
    def Rear(self):
        if self.isEmpty():
            return -1
        return self.queue[self.tail]
    
    def isEmpty(self):
        return self.size == 0
    
    def isFull(self):
        return self.size == self.k
PYEOF"