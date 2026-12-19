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

    def search(self, target):
        return self._search_recursive(self.root, target)

    def _search_recursive(self, current, target):
        if current is None:
            return False
        if target == current.value:
            return True
        if target < current.value:
            return self._search_recursive(current.left, target)
        return self._search_recursive(current.right, target)


bst = BinarySearchTree()
for val in [10, 5, 15, 2, 7, 12, 20]:
    bst.insert(val)

print("Search 7:", bst.search(7))    # True
print("Search 99:", bst.search(99))  # False