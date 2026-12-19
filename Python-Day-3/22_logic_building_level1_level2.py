def is_prime(num):   
     if num <= 1:        
        return False    
        for i in range(2, int(num ** 0.5) + 1):        
            if num % i == 0:            
                return False   
                return True 
def is_armstrong(num):    
    s = str(abs(num))    
    return sum(int(d) ** len(s) for d in s) == abs(num)
print("Prime(29):", is_prime(29), "Armstrong(153):", is_armstrong(153))
print("Primes 1..30:", [x for x in range(1, 31) if is_prime(x)])