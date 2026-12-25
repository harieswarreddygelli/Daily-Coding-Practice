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

        x.Right = y
        y.Left = t2

        y.height = 1 + max(self._height(y.Left), self._height(y.Right))
        x.height = 1 + max(self._height(x.Left), self._height(x.Right))
        return x

    def left_rotate(self, x):
        y = x.Right
        t2 = y.Left

        y.Left = x
        x.Right = t2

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
        if not node:
            return None

        if data < node.data:
            node.Left = self._delete(node.Left, data)
        elif data > node.data:
            node.Right = self._delete(node.Right, data)
        else:
            if not node.Left:
                return node.Right
            if not node.Right:
                return node.Left

            successor = self._min_value_node(node.Right)
            node.data = successor.data
            node.Right = self._delete(node.Right, successor.data)

        node.height = 1 + max(self._height(node.Left), self._height(node.Right))
        balance = self.get_balance(node)

        if balance > 1:
            if self.get_balance(node.Left) < 0:
                node.Left = self.left_rotate(node.Left)
            return self.right_rotate(node)

        if balance < -1:
            if self.get_balance(node.Right) > 0:
                node.Right = self.right_rotate(node.Right)
            return self.left_rotate(node)

        return node

    def search(self, target):
        return self._search(self.root, target)

    def _search(self, node, target):
        if node is None or node.data == target:
            return node
        if target < node.data:
            return self._search(node.Left, target)
        return self._search(node.Right, target)

    def inorder(self):
        return self._inorder(self.root)

    def _inorder(self, node):
        if node is None:
            return []
        return self._inorder(node.Left) + [node.data] + self._inorder(node.Right)

    def preorder(self):
        return self._preorder(self.root)

    def _preorder(self, node):
        if node is None:
            return []
        return [node.data] + self._preorder(node.Left) + self._preorder(node.Right)

    def postorder(self):
        return self._postorder(self.root)

    def _postorder(self, node):
        if node is None:
            return []
        return self._postorder(node.Left) + self._postorder(node.Right) + [node.data]


if __name__ == "__main__":
    tree = AVL()
    for value in [20, 10, 30, 15, 40]:
        tree.insert(value)

    print("Postorder (root last):", tree.postorder())  # [15, 10, 40, 30, 20]

