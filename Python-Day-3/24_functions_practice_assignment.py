def total_marks_args(*marks):    
    return sum(marks) 
def employee_details_kwargs(**details):    
    for k, v in details.items():        
      print(f"{k}: {v}")
c_to_f = lambda c: (c * 9 / 5) + 32 
print("Total (*args):", total_marks_args(80, 90, 85)) 
employee_details_kwargs(name="Karan", role="Engineer", city="Bengaluru") 
print("Fahrenheit:", list(map(c_to_f, [0, 30, 100])))