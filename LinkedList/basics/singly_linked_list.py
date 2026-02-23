class Node:
    """A node in a singly linked list."""
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        """Return a string representation of the node."""
        return f"Node({self.value})"



class SinglyLinkedList:
    """A singly linked list implementation."""
    def __init__(self):
        self.head = None
 
    def is_empty(self):
        """Return True if the list is empty, False otherwise."""
        return self.head is None
    
    def __len__(self):
        """Return the number of nodes in the list."""
        count =0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count
    
    def __repr__(self):
        """Return a string representation of the list."""
        return " -> ".join(str(node) for node in self.to_list())
    
    def to_list(self):
        """Return a list of the values in the list."""
        result=[]
        current=self.head
        while current is not None:
            result.append(current.value)
            current=current.next
        return result
    
    def insert_at_head(self,value):
        """Insert a new node with the given value at the head of the list."""
        new_node=Node(value)
        new_node.next = self.head
        self.head = new_node

    def insert_at_tail(self,value):
        """Insert a new node with the given value at the tail of the list."""
        new_node=Node(value)
        if self.is_empty():
            self.head = new_node
        else:
            current=self.head
            while current.next is not None:
                current=current.next
            current.next = new_node
    
    def insert_after(self, target_value, value):
        """Insert a new node with the given value after the node with the target value."""
        new_node = Node(value)
        current = self.head
        while current is not None:
            if current.value == target_value:
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next
        raise ValueError("Target value not found")

    def insert_before(self, target_value, value):
        """Insert a new node with the given value before the node with the target value."""
        if self.is_empty():
            raise ValueError("List is empty")
        new_node = Node(value)
        current = self.head
        if current.value == target_value:
            new_node.next = current
            self.head = new_node
            return
        
        while current.next is not None:
            if current.next.value == target_value:
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next
        raise ValueError("Target value not found")

    def insert_at_index(self,index,value):
        """Insert a new node with the given value at the given index."""
        if index < 0:
            raise ValueError("Index is negative")
        if index == 0:
            self.insert_at_head(value)
            return
        current=self.head
        if index > len(self):
            raise ValueError("Index is out of range")
        else:
            for _ in range(index-1):
                current=current.next
            new_node=Node(value)
            new_node.next = current.next
            current.next = new_node
                

    def delete_at_head(self):
        """Delete the node at the head of the list."""
        if self.is_empty():
            raise ValueError("List is empty")
        self.head = self.head.next
    
    def delete_at_tail(self):
        """Delete the node at the tail of the list."""
        if self.is_empty():
            raise ValueError("List is empty")
            
        current=self.head
        if current.next is None:
            self.delete_at_head()
            return

        while current.next.next is not None:
            current=current.next
        current.next = None
    
    def delete_value(self,value):
        """Delete the node with the given value."""
        if self.is_empty():
            raise ValueError("List is empty")
        current=self.head
        if current.value == value:
            self.delete_at_head()
            return
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                return 
        raise ValueError("Value not found")

    

    

if __name__ == "__main__":
    ll=SinglyLinkedList()
    ll.insert_at_head(1)
    ll.insert_at_head(2)
    ll.insert_at_head(3)
    ll.insert_after(2,9)
    print(ll)