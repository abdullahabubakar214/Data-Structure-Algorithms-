class TreeNode:
    def __init__(self, x ):
        self.val = x
        self.left = None
        self.right = None

    def __repr__(self):
        return f"TreeNode({self.val})"


   #create Nodes of tree 
t1 = TreeNode(5)
t1.left = TreeNode(3)
t1.right = TreeNode(2)
t1.left.left = TreeNode(5)
t1.left.right = TreeNode(15)
t1.left.left.left = TreeNode(1)
t1.left.left.right = TreeNode(7)
t1.right.left = TreeNode(17)
t1.right.right = TreeNode(55)


#Depth-First Search ->Pre-Order Traversel (T, L, R)    
#recursion
def dfs(self): 
    print(self.val)

    if self.left:
        self.left.dfs()     #recursive call

    if self.right:
        self.right.dfs()    #recursive call

TreeNode.dfs = dfs
# t1.dfs()

#Breadth-first Search   Level-wise search
def bfs(self):
    Queue= [self]               #queue has root node

    while Queue:
        current = Queue.pop(0)     #pop from first index of queue

        print(current.val)

        if current.left:
            Queue.append(current.left)
        if current.right:
            Queue.append(current.right)

TreeNode.bfs = bfs

t1.bfs()

