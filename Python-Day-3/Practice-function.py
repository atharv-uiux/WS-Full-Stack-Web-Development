# Practice (Functions 1 to 5) in Python
# 1. Create a function to print your name.
def print_name(name="Atharv Dange"):
    print(name)


# 2. Create a function to print your institute name.
def print_institute_name(institute="MCA Department (Pune)"):
    print(institute)


# 3. Create a function to print a welcome message.
def print_welcome_message(name="Atharv Dange"):
    print(f"Welcome, {name}! Ready for today's practice session.")


# 4. Create a function to print numbers from 1 to 10.
def print_1_to_10():
    for i in range(1, 11):
        print(i, end=" ")
    print()


# 5. Create a function to print the multiplication table of 25.
def print_table_of_25():
    for i in range(1, 11):
        print(f"25 x {i} = {25 * i}")

if __name__ == "__main__":
    print_name()
    print_institute_name()
    print_welcome_message()
    print_1_to_10()
    print_table_of_25()