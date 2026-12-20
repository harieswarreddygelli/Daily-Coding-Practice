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
        
        
        
    def DeleteAtFront(self):
        if self.head is None:
            return
        self.head = self.head.next
        if self.head is not None:
            self.head.pre = None
    
        
        
        
        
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
        
        
        
    def DeleteAtEnd(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.pre.next = None
        temp.pre = None
        
    
    
    
    def InsertAtaPosition(self, data, pos):
        if pos <= 1 or self.head is None:
            self.InsertAtFront(data)
            return

        temp = self.head
        for _ in range(1, pos - 1):
            if temp.next is None:
                break
            temp = temp.next

        nn = Node(data)
        nn.next = temp.next
        nn.pre = temp
        if temp.next is not None:
            temp.next.pre = nn
        temp.next = nn
        
        
        
    def DeleteAtPosition(self, pos):
        if self.head is None or pos < 1:
            return
        if pos == 1:
            self.DeleteAtFront()
            return

        temp = self.head
        for _ in range(1, pos):
            if temp is None:
                return
            temp = temp.next

        if temp is None:
            return

        if temp.next is not None:
            temp.next.pre = temp.pre
        if temp.pre is not None:
            temp.pre.next = temp.next

        temp.next = None
        temp.pre = None
        
        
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
dl.InsertAtaPosition(22,2)
dl.display()
dl.DeleteAtPosition(2)