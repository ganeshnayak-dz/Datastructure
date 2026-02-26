# Reverse a linked list (recursive)
# Reverse the list using recursion and return the new head.

class Node:
    def __init__(self,value):
        self.value=value
        self.next=None
    
    def __repr__(self):
        return f"Node({self.value})"
    

class SinglyLinkedList:
    def __init__(self):
        self.head=None
    
    def is_empty(self):
        return self.head is None
    
    def __len__(self):
        count=0
        current=self.head
        while current is not None:
            count+=1
            current=current.next
        return count
    
    def __repr__(self):
        return " -> ".join(str(node) for node in self.to_list())
    
    def to_list(self):
        result=[]
        current=self.head
        while current is not None:
            result.append(current.value)
            current=current.next
        return result
    
    def insert_at_head(self,value):
        new_node=Node(value)
        new_node.next=self.head
        self.head=new_node




if __name__ == "__main__":
    ll=SinglyLinkedList()
    ll.insert_at_head(1)
    ll.insert_at_head(2)
    ll.insert_at_head(3)
    print(ll)
    # ll.reverse_list_recursive()
    # print(ll)