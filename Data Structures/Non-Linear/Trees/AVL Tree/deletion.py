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

    def insert(self, data):
        self.root = self._insert(self.root, data)

    def _insert(self, node, data):
        if not node:
            return Node(data)

        if data < node.data:
            node.Left = self._insert(node.Left, data)
        elif data > node.data:
            node.Right = self._insert(node.Right, data)
        else:
            return node

        node.height = 1 + max(self._height(node.Left), self._height(node.Right))
        balance = self.get_balance(node)

        if balance > 1 and data < node.Left.data:
            return self.right_rotate(node)

        if balance < -1 and data > node.Right.data:
            return self.left_rotate(node)

        if balance > 1 and data > node.Left.data:
            node.Left = self.left_rotate(node.Left)
            return self.right_rotate(node)

        if balance < -1 and data < node.Right.data:
            node.Right = self.right_rotate(node.Right)
            return self.left_rotate(node)

        return node

    def delete(self, data):
        self.root = self._delete(self.root, data)

    def _min_value_node(self, node):
        current = node
        while current and current.Left:
            current = current.Left
        return current

    def _delete(self, node, data):
        # 1. Standard BST deletion
        if not node:
            return None

        if data < node.data:
            node.Left = self._delete(node.Left, data)
        elif data > node.data:
            node.Right = self._delete(node.Right, data)
        else:
            # Node with 0 or 1 child
            if not node.Left:
                return node.Right
            if not node.Right:
                return node.Left

            # Node with 2 children: copy inorder successor and delete it
            successor = self._min_value_node(node.Right)
            node.data = successor.data
            node.Right = self._delete(node.Right, successor.data)

        # 2. Update height and rebalance on the way back up
        node.height = 1 + max(self._height(node.Left), self._height(node.Right))
        balance = self.get_balance(node)

        # Left-Left or Left-Right case
        if balance > 1:
            if self.get_balance(node.Left) < 0:
                node.Left = self.left_rotate(node.Left)
            return self.right_rotate(node)

        # Right-Right or Right-Left case
        if balance < -1:
            if self.get_balance(node.Right) > 0:
                node.Right = self.right_rotate(node.Right)
            return self.left_rotate(node)

        return node