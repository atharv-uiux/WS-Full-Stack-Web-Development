def factorial(n):    
    return 1 if n <= 1 else n * factorial(n - 1) 
def fibonacci(n):    
    return n if n <= 1 else fibonacci(n - 1) + fibonacci(n - 2) 
def reverse_string(s):   
     return s if len(s) <= 1 else reverse_string(s[1:]) + s[0] 
print("Factorial(5):", factorial(5)) 
print("Fib(0..6):", [fibonacci(i) for i in range(7)]) 
print("Reverse:", reverse_string("python"))
