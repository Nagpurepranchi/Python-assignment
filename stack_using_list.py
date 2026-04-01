# Program to implement Stack using list and perform operations

# Define Stack class
class Stack:

    # Constructor to initialize empty stack
    def __init__(self):
        self.stack = []

    # Push element into stack
    def push(self, item):
        self.stack.append(item)
        print(item, "pushed into stack")

    # Pop element from stack
    def pop(self):

        # Check if stack is empty
        if self.is_empty():
            print("Stack Underflow")
        else:
            print(self.stack.pop(), "popped from stack")

    # Peek (view top element)
    def peek(self):

        # Check if stack is empty
        if self.is_empty():
            print("Stack is empty")
        else:
            print("Top element is:", self.stack[-1])

    # Check if stack is empty
    def is_empty(self):
        return len(self.stack) == 0

    # Display all elements of stack
    def display(self):
        print("Stack elements:", self.stack)

# Create object of Stack class
s = Stack()

# Push elements into stack
s.push(10)
s.push(20)
s.push(30)

# Display stack elements
s.display()

# Show top element
s.peek()

# Pop element from stack
s.pop()

# Display stack after pop
s.display()