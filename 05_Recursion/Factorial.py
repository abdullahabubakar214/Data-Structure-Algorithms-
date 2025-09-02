

def factorial(n):
    fact = 1
    for i in range(1, n+1):
        # if i < 1:
        #     return 0
        
        fact = fact * i
    return fact

print(f"Factorial is {factorial(5)}")

# Recursive
def fact(n):
    if n<=1:
        return 1
    
    return n * fact(n-1) #This is not "tail recursion"bz at every return it perform an other operation which is multiply by n

for i in range(1, 6):
    print(f"Factorial of {i} is {fact(i)}")

