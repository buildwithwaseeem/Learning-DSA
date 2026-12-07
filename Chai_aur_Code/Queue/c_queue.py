class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.front = self.rear = -1

    def enqueue(self, value):  # insert means enqueue in queue
        if ((self.rear + 1) % self.size) == self.front:
            print("Queue is full.")
        elif self.front == -1:
            self.front = self.rear = 0
            self.items[self.rear] = value
        else:
            self.rear = (self.rear + 1) % self.size
            self.items[self.rear] = value

    def dequeue(self):  # deletion means dequeue in queue
        if self.front == -1:
            print("Queue is Empty.")
        elif self.front == self.rear:
            print(self.items[self.front])
            self.items[self.front] = None
            self.front = self.rear = -1  # 'near' ki jagah 'rear'
        else:
            print(self.items[self.front])
            self.items[self.front] = None
            self.front = (self.front + 1) % self.size


cq = CircularQueue(5)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.enqueue(50)
cq.dequeue()
cq.enqueue(60)
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()