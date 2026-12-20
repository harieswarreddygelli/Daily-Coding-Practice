class Node:
    def __init__(self, data, next=None, pre=None):
        self.data = data
        self.next = next
        self.pre = pre


class Dll:
    def __init__(self):
        self.head = None

    def InsertAtFront(self, data):
        nn = Node(data)
        nn.next = self.head
        if self.head is not None:
            self.head.pre = nn
        self.head = nn
        
    def InsertAtEnd(self, data):
        nn = Node(data)
        if self.head is None:
            self.head = nn
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = nn
        nn.pre = temp

        
    def display(self):
        temp=self.head
        while temp:
            print(f"{temp.data}")
            temp=temp.next


dl = Dll()
dl.InsertAtFront(20)
dl.InsertAtFront(10)  
dl.display()
dl.InsertAtEnd(30)