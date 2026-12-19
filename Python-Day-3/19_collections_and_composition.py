def find_even(numbers):    
    return [num for num in numbers if num % 2 == 0]
    
def add_number(numbers):    
    numbers.append(100) 

vals = [10, 20, 30] 
add_number(vals) 
print("Modified list:", vals, "Evens:", find_even([10, 15, 20, 25, 30]))