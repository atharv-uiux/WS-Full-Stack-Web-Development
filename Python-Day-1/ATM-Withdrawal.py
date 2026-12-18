balance = 1000
withdraw = 3000
if withdraw > 0:
    if withdraw <= balance:
        balance = balance - withdraw
        print("withdrawal Sucessful")
    else:
        print("Insufficient Balance")
else:
    print("Invalid Amount")            