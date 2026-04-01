# Program to implement Queue using list and perform operations

# Define Queue class
class Queue:

    # Constructor to initialize empty queue
    def __init__(self):
        self.queue = []

    # Enqueue (add element to queue)
    def enqueue(self, item):
        self.queue.append(item)
        print(item, "added to queue")

    # Dequeue (remove element from queue)
    def dequeue(self):

        # Check if queue is empty
        if self.is_empty():
            print("Queue Underflow")
        else:
            print(self.queue.pop(0), "removed from queue")

    # Peek (view front element)
    def peek(self):

        # Check if queue is empty
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Front element is:", self.queue[0])

    # Check if queue is empty
    def is_empty(self):
        return len(self.queue) == 0

    # Display all elements of queue
    def display(self):
        print("Queue elements:", self.queue)

# Create object of Queue class
q = Queue()

# Enqueue elements
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

# Display queue
q.display()

# Show front element
q.peek()

# Dequeue element
q.dequeue()

# Display queue after dequeue
q.display()