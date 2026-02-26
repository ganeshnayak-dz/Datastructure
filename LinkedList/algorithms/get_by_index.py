# Get node by index (0-based)
# Return the node at position index, or None if out of range.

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

    def get_by_index(self,index):
        """Get the node at the given index."""
        if index < 0:
            raise ValueError("Index is negative")
        if index >= len(self):
            raise ValueError("Index is out of range")
        current=self.head
        for _ in range(index):
            current=current.next
        return current

if __name__ == "__main__":
    ll=SinglyLinkedList()
    ll.insert_at_head(1)
    ll.insert_at_head(2)
    ll.insert_at_head(3)
    ll.insert_at_head(4)
    ll.insert_at_head(5)
    print(ll)
    print(ll.get_by_index(0))
    print(ll.get_by_index(1))
    print(ll.get_by_index(2))
    print(ll.get_by_index(3))
    print(ll.get_by_index(-1))
    print(ll.get_by_index(10))
    