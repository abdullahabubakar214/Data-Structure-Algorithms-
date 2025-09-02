class Node:
    def __init__ (self, data = None):
        self.val = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

## Push Method
def push(self, val):    
    new_Node = Node(val)  ## new node

    # Case 1 no current Node
    if self.head is None:
        print("Case 1")
        self.head = new_Node
        return

    # Case 2 Reach the end then insert
    print("Case 2")
    last = self.head
    while last.next is not None:
        last = last.next

    last.next = new_Node

LinkedList.push = push  ## we can add the function to class even after


## POP Method
def pop(self):
    if self.head is None:
      raise Exception("Cannot POP, No Value")
   
   ## Case 1 we have one Node
    if self.head.next is None:
        print("Case 1")      
        val = self.head.val
        self.head = None
        return val
   
   ## Case 2 we have 2 or more node
    print("Case 2")
    temp = self.head
    while temp.next is not None:
        prev = temp
        temp = temp.next

    val = temp.val
    prev.next = None 
    return val

LinkedList.pop = pop

##Insert Method
def insert(self, index, val):
    new_node = Node(val)

    ##Case 1 Insert at Start of Linkedlist
    if index == 0:
        print("Case 1")
        new_node.next = self.head
        self.head = new_node
        return
    
    ##Case 2 Insert in Between and at the End
    print("Case 2")
    temp = self.head
    counter = 0
    while temp is not None and counter < index:
        print(counter)
        prev = temp
        temp = temp.next
        counter +=1

    
    new_node.next = temp
    prev.next = new_node
    
LinkedList.insert = insert

##Remove Method

def remove(self, val):

    temp = self.head
    if temp is not None:
        if temp.val == val:
            print("Case 1")
            self.head = temp.next
            temp = None
            return

    while temp is not None:
        if temp.val == val:
            break
        prev = temp
        temp = temp.next


    if temp is None:
        print("Case 3")
        return   

    print("Case 2") 
    prev.next = temp.next
    
LinkedList.remove = remove

#Max and Min
def Max(self):
    max = self.head.val                       # Take first node value as "Max" and compare with other list
    temp = self.head
    if temp is None:
        raise Exception("Linkdedlist is empty")
    
    while temp.next is not None:
        temp = temp.next
        if temp.val > max:
            max = temp.val
    
    return max
            
LinkedList.Max = Max


def remove_Max(self, fun, fun2):
    max_element = fun()
    list = fun2(max_element)
    return list

LinkedList.remove_Max = remove_Max



## Convert to string
def __str__(self):
    ret_str = "["
    temp = self.head
    while temp is not None:
        ret_str +=str(temp.val) +","
        temp = temp.next 

    ret_str = ret_str.rstrip(",")
    ret_str += "]"
    return ret_str

LinkedList.__str__ = __str__

l = LinkedList()
l.push(1)
l.push(2)
l.push(1)
l.push(2)
print(l)

# l.pop()
# print(l)

# l.insert(0,55)
# l.insert(2,7)
# l.insert(9,7)
# print(l)

# l.remove(1)
# l.remove(2)
# l.remove(3)
# l.remove(5)
# print(l)

print(l.Max())

l.remove_Max(remove(), Max())