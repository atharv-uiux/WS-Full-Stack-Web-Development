square = lambda num: num * num 
check = lambda num: "Even" if num % 2 == 0 else "Odd" 
print(square(5), check(10), check(15)) 
numbers = [1, 2, 3, 4, 5] 
print("Squares:", list(map(lambda n: n * n, numbers))) 
print("Evens:", list(filter(lambda n: n % 2 == 0, [10, 15, 20, 25, 30])))
