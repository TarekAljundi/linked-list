class Node:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next
    
class LinkedList:
    def __init__(self, head: Node = None):
        self.head=head
    
    def insert_at_beginning(self,value):
        new_node=Node(value)
        if self.head == None:
            self.head =new_node
            return
        new_node.next=self.head
        self.head = new_node
    
    
    def insert_at_end(self,value):
        
        new_node=Node(value)
        
        if self.head == None:
            self.head =new_node
            return
        
        current = self.head
        while current.next != None:
            current=current.next
        
        current.next=new_node   
    
    
    def delete_value(self,value):
        
        if self.head == None:
            print("You can't delete (empty linked list)")
            return
        
        
        if self.head.data == value:
            self.head =self.head.next
            return
        
        current=self.head
        found=False
        
        while current.next!=None :
            if  current.next.data == value :
                found=True
                break
            current = current.next
        if found==True:
            current.next=current.next.next
        else:
            print(f"{value} was not found in the linked list")
            
    
    
    def search(self,value):
        
        if self.head == None:
            print("empty linked list")
            return
        
        current=self.head
        found=False
                
        while current !=None:
            if  current.data == value :
                found=True
                break
            current = current.next
            
        return found
        
    
    def display(self):
        
        if self.head == None:
            print("There is no Data in this linked list")
            return
        current = self.head
        while current !=None:
            if current.next != None:
                print(current.data,end=" -> ")
            else:
                print(current.data,end=" -> None\n")
            current = current.next
            



linked_list = LinkedList()
linked_list.insert_at_end(10)
linked_list.insert_at_end(20)
linked_list.insert_at_beginning(5)
linked_list.display()   # Output: 5 -> 10 -> 20 -> None

linked_list.delete_value(10)
linked_list.display()   # Output: 5 -> 20 -> None

print(linked_list.search(20))  # Output: True
print(linked_list.search(50))  # Output: False
            
                  
    
      