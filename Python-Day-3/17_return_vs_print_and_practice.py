def add(a, b):    
    return a + b 
def multiply(a, b):    
    return a * b 
print("Chained:", multiply(add(10, 20), 5))  
def calculate(a, b):    
    return a + b, a - b, a * b 
x, y, z = calculate(20, 10) 
print("Add/Sub/Mul:", x, y, z)