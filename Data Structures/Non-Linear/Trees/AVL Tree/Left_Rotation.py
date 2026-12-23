class Node:
    def __init__(self, data):
        self.data = data
        self.Left = None
        self.Right = None
        self.height = 1


class AVL:
    def __init__(self):
        self.root = None

    def _height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        if not node:
            return 0
        return self._height(node.Left) - self._height(node.Right)

    def right_rotate(self, y):
        x = y.Left
        t2 = x.Right

        # Perform rotation
        x.Right = y
        y.Left = t2

        # Update heights (child first, then new parent)
        y.height = 1 + max(self._height(y.Left), self._height(y.Right))
        x.height = 1 + max(self._height(x.Left), self._height(x.Right))
        return x

    def left_rotate(self, x):
        y = x.Right
        t2 = y.Left

        # Perform rotation
        y.Left = x
        x.Right = t2

        # Update heights (child first, then new parent)
        x.height = 1 + max(self._height(x.Left), self._height(x.Right))
        y.height = 1 + max(self._height(y.Left), self._height(y.Right))
        return y