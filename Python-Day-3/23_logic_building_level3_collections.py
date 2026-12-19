def second_largest(numbers):   
     uniq = sorted(set(numbers))    
     return uniq[-2] if len(uniq) >= 2 else None 
def count_frequency(numbers):    
    freq = {}    
    for n in numbers:        
        freq[n] = freq.get(n, 0) + 1    
        return freq 
def common_elements(l1, l2):   
     return [x for x in l1 if x in l2] 
print("2nd largest:", second_largest([10, 20, 30, 40, 40])) 
print("Freq:", count_frequency([10, 20, 10, 30]))
print("Common:", common_elements([1, 2, 3], [2, 3, 4]))