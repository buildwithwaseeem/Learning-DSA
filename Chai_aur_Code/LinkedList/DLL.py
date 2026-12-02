class Node:
    def __init__(self,value=None):
        self.data = value
        self.next = None
        self.prev = None

class DLL:
    def __init__(self):
        self.head = None

    def insertAtEnd(self,value):
        temp = Node(value)
        if(self.head == None):
            self.head = temp
            return
        t = self.head
        while(t.next != None):
            t = t.next

        t.next = temp
        temp.prev = t 

    def insertAtBeg(self,value):
        temp = Node(value)
        if(self.head == None):
            self.head = temp
            return
        temp.next = self.head
        self.head.prev = temp
        self.head = temp

    def insertAtMid(self,value,x):
        t = self.head

        while(t.next != None):
            if(t.data == x):
                break
            else:
                t = t.next
        temp = Node(value)
        temp.next = t.next
        t.next.prev = temp
        t.next = temp
        temp.prev = t

    def printDLL(self):
        t1 = self.head
        while t1 != None:          # till t1 becomes null
            print(t1.data , end =" <--> ")         # prints every node data
            t1 = t1.next

    def DelDLL(self,value):
        if(self.head == None):
            print("LinkedList is empty.")
            return

        t = self.head
        if(t.data == value):
            self.head = t.next
            self.head.prev = None
            return
        while(t.next != None):
            if(t.data == value):
                t.prev.next = t.next
                t.next.prev = t.prev
                return
            else:
                t = t.next
        if(t.data == value):
            t.prev.next = None

obj = DLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtEnd(40)
obj.insertAtBeg(5)
obj.insertAtMid(50,20)          #5 <--> 10 <--> 20 <--> 50 <--> 30 <--> 40 <-->
obj.insertAtMid(50,30)
obj.DelDLL(5)
obj.DelDLL(50)
obj.DelDLL(40)
obj.printDLL()