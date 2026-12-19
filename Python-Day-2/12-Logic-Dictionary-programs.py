# Logic-building programs (Dictionary operations 1 to 12) in Python
from collections import defaultdict

# 1. Create a student record using a dictionary
def create_student_record(name, roll_no, marks, courses):
    return {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "courses": courses,
    }

# 2. Find the student with the highest marks
def highest_marks_student(students):
    return max(students, key=lambda s: s["marks"])

# 3. Calculate the average marks of students
def average_marks(students):
    if not students:
        return 0
    return sum(s["marks"] for s in students) / len(students)

# 4. Count the frequency of words in a sentence
def word_frequency(sentence):
    freq = {}
    for word in sentence.lower().split():
        word = word.strip(".,!?;:\"'()")
        freq[word] = freq.get(word, 0) + 1
    return freq

# 5. Count the frequency of characters in a string
def char_frequency(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

# 6. Merge two dictionaries
def merge_dicts(d1, d2):
    return d1 | d2

# 7. Find common keys between two dictionaries
def common_keys(d1, d2):
    return list(d1.keys() & d2.keys())

# 8. Sort a dictionary by values
def sort_dict_by_values(d, descending=False):
    return dict(sorted(d.items(), key=lambda item: item[1], reverse=descending))

# 9. Create a phone book application
def phone_book_demo():
    phone_book = {"Atharv": "9876543210", "Rohan": "9123456780"}
    phone_book["Sneha"] = "9988776655"      
    lookup = phone_book.get("Rohan", "Not found")
    phone_book.pop("Atharv", None)          
    return lookup, phone_book

# 10. Create a product inventory system
def inventory_demo():
    inventory = {
        "Laptop": {"qty": 5, "price": 55000},
        "Mouse": {"qty": 20, "price": 600},
    }
    inventory["Mouse"]["qty"] -= 2            
    inventory["Keyboard"] = {"qty": 12, "price": 1200}
    total_value = sum(v["qty"] * v["price"] for v in inventory.values())
    return inventory, total_value

# 11. Store multiple student records using a list of dictionaries
def store_students():
    return [
        create_student_record("Atharv", 71, 88, ["Python", "DBMS"]),
        create_student_record("Sneha", 72, 94, ["Python", "AI"]),
        create_student_record("Rohan", 73, 79, ["DBMS", "OS"]),
        create_student_record("Vikram", 74, 91, ["Python", "OS"]),
    ]

# 12. Group students based on their courses
def group_students_by_course(students):
    grouped = defaultdict(list)
    for student in students:
        for course in student["courses"]:
            grouped[course].append(student["name"])
    return dict(grouped)


if __name__ == "__main__":
    students = store_students()
    d1 = {"a": 10, "b": 25, "c": 5}
    d2 = {"b": 30, "d": 15}

    print("1. Single record:", students[0])
    print("2. Top student:", highest_marks_student(students))
    print("3. Average marks:", average_marks(students))
    print("4. Word freq:", word_frequency("Python is fun, and Python is powerful!"))
    print("5. Char freq:", char_frequency("banana"))
    print("6. Merged dicts:", merge_dicts(d1, d2))
    print("7. Common keys:", common_keys(d1, d2))
    print("8. Sorted by value:", sort_dict_by_values(d1))
    print("9. Phone book:", phone_book_demo())
    print("10. Inventory:", inventory_demo())
    print("11. All students count:", len(students))
    print("12. Grouped by course:", group_students_by_course(students))