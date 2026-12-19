#Combined Collection Practice (Assignments 1 to 10) in Python
from collections import defaultdict
# 1. Student marks management (List + Dictionary)
def student_marks_management():
    marks = {"Atharv": [88, 92, 85], "Sneha": [95, 90, 94], "Rohan": [78, 82, 80]}
    averages = {name: round(sum(scores) / len(scores), 2) for name, scores in marks.items()}
    return marks, averages


# 2. Remove duplicate student names (List + Set)
def remove_duplicate_names(names):
    return list(dict.fromkeys(names)) 


# 3. Product inventory (Dictionary + List)
def product_inventory():
    inventory = {
        "Electronics": ["Laptop", "Mouse", "Keyboard"],
        "Stationery": ["Notebook", "Pen"],
    }
    inventory["Electronics"].append("Monitor")
    return inventory


# 4. Employee records (List + Dictionary)
def employee_records():
    employees = [
        {"id": 101, "name": "Atharv", "role": "Developer", "salary": 65000},
        {"id": 102, "name": "Sneha", "role": "Analyst", "salary": 58000},
        {"id": 103, "name": "Rohan", "role": "Tester", "salary": 50000},
    ]
    return employees


# 5. Contact book (Dictionary)
def contact_book_demo():
    contacts = {"Atharv": "9876543210", "Sneha": "9988776655"}
    contacts["Rohan"] = "9123456780"     
    contacts["Atharv"] = "9000011111"     
    found = contacts.get("Sneha", "Not found")
    return found, contacts


# 6. Course enrollment system (Set + Dictionary)
def course_enrollment_system():
    enrollments = {
        "Python": {"Atharv", "Sneha", "Vikram"},
        "DBMS": {"Sneha", "Rohan", "Atharv"},
        "AI": {"Vikram", "Ananya"},
    }
    enrollments["Python"].add("Rohan")
    return enrollments


# 7. Shopping cart (List + Dictionary)
def shopping_cart_demo():
    cart = [
        {"item": "Coffee Beans", "price": 450, "qty": 2},
        {"item": "Mug", "price": 250, "qty": 1},
    ]
    total = sum(entry["price"] * entry["qty"] for entry in cart)
    return cart, total


# 8. Word frequency counter (Dictionary)
def word_frequency_counter(text):
    freq = {}
    for word in text.lower().split():
        clean = word.strip(".,!?;:\"'()")
        freq[clean] = freq.get(clean, 0) + 1
    return freq


# 9. Find common subjects among students (Set)
def common_subjects(student_subjects):
    if not student_subjects:
        return set()
    return set.intersection(*student_subjects)


# 10. Student ranking system (List + Dictionary)
def student_ranking_system(students):
    ranked = sorted(students, key=lambda s: s["marks"], reverse=True)
    return [{"rank": idx + 1, **s} for idx, s in enumerate(ranked)]


if __name__ == "__main__":
    print("1. Marks & Averages:", student_marks_management())
    print("2. Unique Names:", remove_duplicate_names(["Atharv", "Sneha", "Atharv", "Rohan"]))
    print("3. Inventory:", product_inventory())
    print("4. Employees:", employee_records())
    print("5. Contact Book:", contact_book_demo())
    print("6. Enrollments:", course_enrollment_system())
    print("7. Shopping Cart:", shopping_cart_demo())
    print("8. Word Freq:", word_frequency_counter("Data science is fun and data is key"))

    subj_sets = [
        {"Python", "DBMS", "OS"},
        {"DBMS", "OS", "AI"},
        {"OS", "Networks", "DBMS"},
    ]
    print("9. Common Subjects:", common_subjects(subj_sets))

    student_list = [
        {"name": "Atharv", "marks": 88},
        {"name": "Sneha", "marks": 96},
        {"name": "Rohan", "marks": 81},
    ]
    print("10. Rankings:", student_ranking_system(student_list))