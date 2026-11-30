'''Assignment solution------->'''
#1. 
class Node:
    def __init__(self,item=None,next=None):
        self.item=item
        self.next=next
#2
class SLL:
    def __init__(self,start=None):
        self.start = start
#3
    def is_empty(self):
        return self.start==None
#4
    def insert_at_start(self,data):
        n=Node(data,self.start)
        self.start =n 
#5
    def insert_at_last(self,data):
        n =Node(data)
        if not self.is_empty():
            temp =self.start
            while temp.next is not None:
                temp =temp.next
            temp.next =n
        else:
            self.start=n
#6
    def search(self,data):
        temp =self.start
        while temp is not None:
            if temp.item==data:
                return temp
            temp=temp.next
        return None
#7
    def insert_after(self,temp,data):
        if temp is not None:
            n=Node(data,temp.next)
            temp.next = n
#8
    def print_list(self):
        temp=self.start
        while temp is not None:
            print(temp.item,end=' ')
            temp=temp.next
#9


#driver code
mylist =SLL()
mylist.insert_at_start(20)
mylist.insert_at_start(10)
mylist.insert_at_last(30)
mylist.insert_after(mylist.search(20) ,25)
mylist.print_list()
print()