class Node:
    def __init__(self, info, next=None):
        self.data = info
        self.next = next

class SLL:
    def __init__(self, head=None):
        self.head = head

    # insertion operation
    def insertAtEnd(self, value):
        temp = Node(value)
        if self.head != None:
            t1 = self.head
            while t1.next != None:
                t1 = t1.next
            t1.next = temp
        else:
            self.head = temp


    def insertAtBeg(self,value):
        temp = Node(value)
        temp.next = self.head
        self.head = temp


    def insertInMid(self,value,x):
        temp = Node(value)
        t1 = self.head

        while(t1.next != None):
            if(t1.data == x):
                temp.next = t1.next
                t1.next = temp
            t1 = t1.next

    def deleteLL(self,value):
        t1 = self.head
        prev = t1
        if(t1.data == value):
            self.head = t1.next
        while(t1.next != None):
            if(t1.data == value):
                prev.next = t1.next
                break
            else:
                prev = t1
                t1 = t1.next
        if(t1.data == value):
            prev.next = None

    # testing / printing
    def printLL(self):
        t1 = self.head
        while t1 != None:          # till t1 becomes null
            print(t1.data)         # prints every node data
            t1 = t1.next           # next node move

obj = SLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtBeg(4)
obj.insertInMid(40,20)
obj.deleteLL(30)
obj.printLL()                      # Function call 



