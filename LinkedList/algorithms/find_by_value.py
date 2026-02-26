# Find / search by value
# Return the first node with the given value, or None if not found.
# Optionally return the index instead of the node.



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
    
    def find_by_value(self,value):
        current=self.head
        if current is None:
            return None
        if current.value==value:
            return current
        while current.next is not None:
            if current.next.value==value:
                return current.next
            current=current.next
        return None

if __name__ == "__main__":
    ll=SinglyLinkedList()
    ll.insert_at_head(1)
    ll.insert_at_head(2)
    ll.insert_at_head(3)
    ll.insert_at_head(4)
    ll.insert_at_head(5)
    print(ll)
    print(ll.find_by_value(3))
    print(ll.find_by_value(6))
