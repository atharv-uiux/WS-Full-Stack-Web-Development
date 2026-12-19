name = "Rahul"  
def display_shadowed():    
    name = "Priya"     
    print("Inside:", name)
display_shadowed() 
print("Outside:", name) 

count = 10 
def update():    
    global count    
    count = 20
    
update() 
print("Updated global count:", count)