class Queue:
    def __init__(self):
        self.size = 5
        self.q = list(range(self.size))
        self.i = 0    #"i" is in and "o" is out
        self.o = 0
        self.is_empty = True
        self.is_full = False

#Circular increment Function
def _increment(self, index):
    if index + 1 == self.size:
        return 0
    else:
        return index + 1

Queue._increment = _increment

#Qnqueue Function
def enqueue(self, val):
    if self.is_full:
        raise Exception("Queue is Full")
    
    self.q[self.i] = val
    self.i = self._increment(self.i)

    if self.i == self.o:
        self.is_full = True
    
    self.is_empty = False

Queue.enqueue = enqueue

#Dequeue Functions
def dequeue(self):
    if self.is_empty:
        raise Exception("Queue is Empty")
    
    ret = self.q[self.o]
    self.o = self._increment(self.o)

    if self.i == self.o:
        self.is_empty = True
    
    self.is_full = False
    return ret
    
Queue.dequeue = dequeue

#String Function
def __str__(self):
    return f"Queue: {self.q}, in: {self.o}, out: {self.i}" 

Queue.__str__= __str__

l = Queue()

l.enqueue(1)
l.enqueue(2)
l.enqueue(3)
l.enqueue(4)
l.enqueue(5)
# l.enqueue(6)     # queue is Full
print(l)

print(l.dequeue())
print(l.dequeue())

l.enqueue(6)
print(l.dequeue())

print(l)




# s = ["red", "blue", "red", "green", "blue", "blue"]

# d=[]


# for i in s:
#     if i in d:
#         s[i] +=1
#     else:
#         s[i] = 1


# from collections import Counter

# cnt = Counter()

# for i in ["red", "blue", "red", "green", "blue", "blue"]:
#     cnt[i] = cnt[i] + 1

# print(cnt)