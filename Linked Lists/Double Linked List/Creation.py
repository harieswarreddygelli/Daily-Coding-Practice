class Node:
    def __init__(self, data, next=None, pre=None):
        self.data = data
        self.next = next
        self.pre = pre


class Dll:
    def __init__(self):
        self.head = None


dl = Dll()  # Creates an empty doubly linked list (dl.head is None)
