class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def find_min(node):
    current = node
    while current.left is not None:
        current = current.left
    return current


def delete_node(root, value):
    if root is None:
        return None

    if value < root.value:
        root.left = delete_node(root.left, value)
    elif value > root.value:
        root.right = delete_node(root.right, value)
    else:
        # Case 1 & Case 2: 0 or 1 child
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left

        # Case 3: 2 children -> replace with smallest in right subtree
        successor = find_min(root.right)
        root.value = successor.value
        root.right = delete_node(root.right, successor.value)

    return root


# Build sample tree: 10 with left 5 and right 15
root = Node(10)
root.left = Node(5)
root.right = Node(15)

root = delete_node(root, 5)
print("Left child after deleting 5:", root.left)