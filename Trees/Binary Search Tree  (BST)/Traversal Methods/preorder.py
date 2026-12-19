class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert_recursive(self.root, value)

    def _insert_recursive(self, current, value):
        if current is None:
            return Node(value)
        if value < current.value:
            current.left = self._insert_recursive(current.left, value)
        elif value > current.value:
            current.right = self._insert_recursive(current.right, value)
        return current

    def preorder(self):
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, current, result):
        if current is not None:
            result.append(current.value)
            self._preorder_recursive(current.left, result)
            self._preorder_recursive(current.right, result)


bst = BinarySearchTree()
for val in [10, 5, 15, 2, 7]:
    bst.insert(val)

print("Preorder:", bst.preorder())  # [10, 5, 2, 7, 15]