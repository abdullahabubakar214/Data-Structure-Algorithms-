l =[6,5,4,3,2,1]

#Sum of list
def sum_of_List(list):
    sum = 0

    for i in list:
        sum += i   
    return sum

# print(sum_of_List(l))

#recursion
def recursion_sum(list):
    if len(list) == 0:
        return 0
    
    return list[0] + recursion_sum(list[1:])

# print(recursion_sum(l))

#Max from list
def Max_From_List(list):
    max_val = list[0]
    
    for i in list[1:]:
        if i > max_val:
            max_val = i
    
    # list.remove(max_val)        # we remove from this also
    # return list

    return max_val

print(Max_From_List(l))

#removing max from list
def remove_Max(list,fun):
    max_element = fun(list)
    list.remove(max_element)
    return list

print(remove_Max(l, Max_From_List))

