class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Creating nodes and linking them manually
root = Node(10)
root.left = Node(5)
root.right = Node(15)
root.left.left = Node(2)

print("Root:", root.value)
print("Left child:", root.left.value)
print("Right child:", root.right.value)