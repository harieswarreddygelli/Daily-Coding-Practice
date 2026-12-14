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
        temp = self.head
        while temp:
            print(f"{temp.data}")
            temp = temp.next


def anymod(lils):
    while True:
        print("=" * 30)
        print("Choose option:")
        print("1. Insertion at Front.")
        print("2. Insertion at End.")
        print("3. Insertion at a particular position.")
        print("4. Deletion at Front.")
        print("5. Deletion at End.")
        print("6. Deletion at a particular position.")
        print("7. Display The list.")
        print("8. Exit.")
        print("=" * 30)

        d = int(input("Enter option: "))
        if d == 1:
            k = input("Enter data You Want to add at front: ")
            lils.InsertAtFront(k)
            print("The List after Modification.")
            lils.display()
        elif d == 2:
            k = input("Enter data You Want to add at End: ")
            lils.InsertAtEnd(k)
            print("The List after Modification.")
            lils.display()
        elif d == 3:
            k = input("Enter data You Want to add at a particular position: ")
            n = int(input("Enter the position: "))
            lils.InsertAtaPosition(k, n)
            print("The List after Modification.")
            lils.display()
        elif d == 4:
            lils.DeleteAtFront()
            print("The List after Deletion At Front.")
            lils.display()
        elif d == 5:
            lils.DeleteAtEnd()
            print("The List after Deletion at End.")
            lils.display()
        elif d == 6:
            k = int(input("Enter The position you want to delete: "))
            lils.DeleteAtPosition(k)
            print("The List after Modification.")
            lils.display()
        elif d == 7:
            print("The List :")
            lils.display()
        elif d == 8:
            print("=" * 10, "Thanks for Using", "=" * 10)
            break
        else:
            print("Enter a Correct Option:")
            continue

        a = input("Do you want to make any more operations: (y/n) ").strip().lower()
        if a != "y":
            print("=" * 10, "Thanks for Using", "=" * 10)
            break


a = int(input("Enter size of data you want to insert: "))
lils = Dll()
print("Enter data: ")
for _ in range(a):
    li = input("")
    lils.InsertAtEnd(li)

print("The Entered Data: ")
lils.display()

ans = input("Do you want to make any more operations: (y/n) ").strip().lower()
if ans == "y":
    anymod(lils)