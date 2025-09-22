class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class SLL:
    head =None
    def append(self,data):
        new_node =Node(data)
        if not self.head:
            self.head =new_node
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
                temp.next=new_node
    def traversal(self):
                    temp =self.head
                    while(temp):
                        print(temp.data,end="->")
                        temp=temp.next
                        print("None")