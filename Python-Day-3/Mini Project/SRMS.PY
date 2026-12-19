def calculate_total_marks(m1, m2, m3):   
    return m1 + m2 + m3 
def calculate_percentage(total):    
    return round(total / 3, 2) 
def check_result(percentage):   
     if percentage >= 90:      
        return "Pass (Grade A+)"    
     elif percentage >= 75:       
        return "Pass (Grade A)"    
     elif percentage >= 60:       
        return "Pass (Grade B)"    
     elif percentage >= 40:      
        return "Pass (Grade C)"   
     return "Fail" 
def generate_report(name, m1, m2, m3):    
    total = calculate_total_marks(m1, m2, m3)    
    percentage = calculate_percentage(total)    
    status = check_result(percentage)    
    print(f"Student: {name} | Total: {total}/300 | Percentage: {percentage}% | Result: {status}")

if __name__ == "__main__":   
     generate_report("Rahul", 85, 78, 92)    
     generate_report("Priya", 94, 91, 96)    
     generate_report("Amit", 32, 38, 35)
