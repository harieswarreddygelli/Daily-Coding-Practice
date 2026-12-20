class Node:
    def __init__(self, data, next=None, pre=None):
        self.data = data
        self.next = next
        self.pre = pre


class Dll:
    def __init__(self):
        self.head = None
        
    def InsertAtFront(self,data):
        nn=Node(data)
        nn.next=self.head
        if self.head is not None:
            self.head.pre = nn
        self.head=nn
        

dl = Dll()  # Creates an empty doubly linked list (dl.head is None)
dl.InsertAtFront(10)
dl.InsertAtFront(20)
