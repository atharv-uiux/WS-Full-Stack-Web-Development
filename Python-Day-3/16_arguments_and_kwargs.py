def student_kw(name, age, city):   
     print(name, age, city) 
     student_kw(age=22, city="Pune", name="Rahul") 
     
def register_student(name, course="Python Full Stack"):    
    print(name, "-", course) 
    register_student("Rahul") 
    register_student("Priya", "MERN Stack") 

def add_numbers(*numbers):    
    print("Total:", sum(numbers)) 

def print_student_details(**details):   
     for key, value in details.items():       
         print(key, ":", value) 

add_numbers(10, 20, 30, 40)
print_student_details(name="Rahul", age=22, city="Pune", course="Python") 