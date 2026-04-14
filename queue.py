from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()
    
    def enqueue(self,x):
        self.queue.append(x)
    
    def is_empty(self):
        return len(self.queue) == 0
    
    def dequeue(self):
        if self.is_empty():
            return 'The queue is empty'
        return self.queue.popleft()
        
    def peek(self):
        if self.is_empty():
            return 'The queue is empty'
        return self.queue[0]
        
    def display(self):
        return list(self.queue)
            
        
        



q = Queue()

q.enqueue(10)
q.enqueue(90)
q.enqueue(80)
q.enqueue(12)
q.enqueue(9)

print(q.display())
print(q.dequeue())
print(q.display())

print(q.peek())
