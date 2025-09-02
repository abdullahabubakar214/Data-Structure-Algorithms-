class BST:
    def __init__(self, val, parent=None):
        self.val = val  
        self.left =None
        self.right = None
        self.parent = parent     #extra      # Keep track of the parent node


    def insert(self ,val):
        if val < self.val:                      #insert into left
            if self.left is None:
                new_Node = BST(val, parent=self)      #create new TreeNode
                self.left = new_Node
            else:
                self.left.insert(val)
        else:  #greater
            if self.right is None:
                self.right = BST(val, parent = self)
            else:
                self.right.insert(val)

    
    def inorder_Traversal(self):        #inorder treversal in BST always give sorted value
        if self.left:
            self.left.inorder_Traversal()
        
        print(self.val)

        if self.right:
            self.right.inorder_Traversal()

    #BST Search
    def search(self, val):

        if self.val is None:        #Base case
            print("Value not found")
            return None
        
        #if value match at root node
        if self.val == val:
            print("Value found ", val)
            return self.val     #return the founded node
        
        #left side 
        if val < self.val:
            print("Going left side of", self.val)
            if self.left is None:           #Base case ->if value not found
                print("Value not Found")
                return None
            
            self.left.search(val)

        #Right Side
        else: 
            print("Going Right side of", self.val)
            if self.right is None:            #Base case ->if value not found
                print("Value not Found")
                return None
           
            self.right.search(val)

    def delete(self, val):
        













b = BST(5)

# print(b.val)
b.insert(1)
b.insert(20)
b.insert(10)
b.insert(50)
b.insert(30)
b.insert(40)
b.insert(60)

# b.inorder_Traversal()

b.search(40)