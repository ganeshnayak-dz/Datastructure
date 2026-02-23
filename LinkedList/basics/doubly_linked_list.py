class Node:
    def __init__(self,value):
        self.value=value
        self.next=None
        self.prev=None

    def __repr__(self):
        """Return a string representation of the node."""
        return f"Node({self.value})"  
    
class DoublyLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
    
    def is_empty(self):
        """Return True if the list is empty, False otherwise."""
        return self.head is None
    
    def __len__(self):
        """Return the number of nodes in the list."""
        count=0
        current=self.head
        while current is not None:
            count+=1
            current=current.next
        return count
    
    def to_list(self):
        """Return a list of the values in the list."""
        result=[]
        current=self.head
        while current is not None:
            result.append(current.value)
            current=current.next
        return result

    def __repr__(self):
        """Return a string representation of the list."""
        return " -> ".join(str(node) for node in self.to_list())
    
    def insert_at_head(self,value):
        "Insert a value at the beginning of the list."
        new_node=Node(value)
        if self.is_empty():
            self.head=new_node
            self.tail=new_node
        else:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
    
    def insert_at_tail(self,value):
        """Insert a value at the end of the list."""
        new_node=Node(value)
        if self.is_empty():
            self.head=new_node
            self.tail=new_node
        else:
            new_node.prev=self.tail
            self.tail.next=new_node
            self.tail=new_node

    def insert_after(self, target_value, value):
    
        """Insert a value after the node with the target value."""
        new_node=Node(value)
        if self.is_empty():
            raise ValueError("List is empty")
        current=self.head
        while current is not None:
            if current.value == target_value:
                new_node.next=current.next
                new_node.prev=current
                current.next.prev=new_node
                current.next=new_node
                return
            current=current.next
        raise ValueError("Target value not found")
    
    def delete_at_head(self):
        """Delete the node at the head of the list."""
        if self.is_empty():
            raise ValueError("List is empty")
        self.head=self.head.next
        self.head.prev=None
    
    def delete_at_tail(self):
        """Delete the node at the tail of the list."""
        if self.is_empty():
            raise ValueError("List is empty")
        
        current=self.tail
        if current.prev is None:
            self.delete_at_head()
            return
        
        current.prev.next=None
        self.tail=current.prev



if __name__ == "__main__":
    ll=DoublyLinkedList()
    ll.insert_at_head(1)
    ll.insert_at_head(2)
    ll.insert_at_head(3)
    ll.insert_at_tail(4)
    ll.insert_at_tail(5)
    print(ll)
    
