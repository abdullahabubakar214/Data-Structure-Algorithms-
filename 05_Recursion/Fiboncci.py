# a series of no. where each number is the sum of two number before it.
#The sequence starts with 0 and 1, and then continues with the numbers 1, 2, 3, 5, 8, 13, 21, and so on.

#formula for Fibonacci number is Fib(n)= Fib(n-1) + Fib(n-2). 

#recurion  -> slow but readable
def fib(n):
    if n<=1:
        return 1
    return fib(n-1) + fib(n-2)

print(f"Fiboncci is {fib(5)}")

#itertion -> Fast
def fib(n):
    a, b = 0, 1
    for i in range(n):
        a, b = b, a+b

    return a

print(f"Fiboncci is {fib(6)}")

#recursion and Fast 
def fib(n, a=0, b=1):
    if n == 0:
        return a
    
    return fib(n-1, b, a+b)   #tail recursion-> intermideate caller is removed, Everything is done at last call

fib(5)
