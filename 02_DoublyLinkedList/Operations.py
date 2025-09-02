class Node:
    def __init__(self, data= None):
        self.val = data
        self.next = None
        self.prev = None

class Doubly:
    def __init__ (self):
        self.head = None

##Push
def push(self, val):
    new_node = Node(val)

    ##Case 1
    if self.head is None:
        print("Case 1")
        self.head = new_node
        return
    
    ##Case 2
    print("Case 2")
    temp = self.head
    while temp.next is not None:
        temp = temp.next

    temp.next = new_node
    new_node.prev = temp

Doubly.push = push

##Pop
def pop(self):
    ##Case 1 
    if self.head is None:
        print("Case 1")
        raise Exception("No Value Exist")
    
    ##case 2 
    if self.head.next is None:
        print("Case 2")
        val = self.head.val
        self.head = None
        return val
    
    print("Case 3")
    temp = self.head
    while temp.next is not None:
        prev = temp
        temp = temp.next

    val = temp.val
    prev.next  = None
    return val

Doubly.pop = pop

##Insertion
def insert(self, index, val):
    new_node = Node(val)

    ##Case 1 insert at head or start
    if index == 0:
        print("Case 1")
        new_node.next = self.head
        if self.head is not None:   # check if orignal head node exist
            self.head.prev = new_node
        self.head = new_node
        return

    ##Case 2
    print("Case 2")
    temp = self.head
    counter = 0
    while temp is not None and counter < index:
        prev = temp 
        temp = temp.next 
        counter +=1

    new_node.next = temp
    if temp is not None:
        temp.prev = new_node

    prev.next = new_node
    new_node.prev = prev

Doubly.insert = insert

##Remove
def remove(self, val):

    #Case 1
    temp = self.head
    if temp is not None:
        if temp.val == val:
            print("Case 1")
            
            self.head = temp.next
            if self.head is not None:   # Check new self.head exist
                self.head.prev = None
                return  

    print("Case 2")
    while temp is not None:
        prev = temp
        temp = temp.next 
        if temp.val == val:
            break
    
    prev.next = temp.next 
    if temp.next is not None:
        temp.next.prev = prev
        return

Doubly.remove = remove        

def __str__(self):
    ret_str = "["

    temp = self.head
    while temp is not None:
        ret_str +=str(temp.val) + "," 
        temp = temp.next
    ret_str = ret_str.rstrip(",")
    ret_str += "]"
    return ret_str

Doubly.__str__=__str__

l = Doubly()

l.push(1)
l.push(2)
l.push(3)
l.push(4)

print(l)

# l.pop()

# l.insert(0, 11)
# l.insert(2, 12)
l.insert(8, 13)
# print(l)

# l.remove(1)
# l.remove(12)
# l.remove(2)
# l.remove(11)
# l.remove(3)
# l.remove(4)

print(l)    

def push(self, val):
    insert(len(pop), val)