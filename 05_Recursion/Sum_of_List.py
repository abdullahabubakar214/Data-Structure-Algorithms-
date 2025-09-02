#Iteration
l = [1,2,3,4,5]

def sum_of_List(l):
    sum = 0
    for i in l:
        sum += i
    return sum

print(sum_of_List(l))

#Recursion                           [1,2,3,4,5]-->[head + Tail]
l = [1,2,3,4,5]
def sum_of_List(l):
    if len(l) == 0:                  #Base Case; Empty List
        return 0
    
    return l[0] + sum_of_List(l[1:]) 

print(sum_of_List(l))


