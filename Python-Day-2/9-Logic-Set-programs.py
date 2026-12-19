# Logic-building programs (Set 1 to 9) in Python
# 1. Remove duplicates from a list using a set
def remove_duplicates_set(lst):
    return list(set(lst))

# 2. Find common elements in two lists
def common_elements(list1, list2):
    return list(set(list1) & set(list2))

# 3. Find unique elements in two lists (symmetric difference)
def unique_elements(list1, list2):
    return list(set(list1) ^ set(list2))

# 4. Find elements present in the first list but not the second
def difference_elements(list1, list2):
    return list(set(list1) - set(list2))

# 5. Check whether one set is a subset of another
def is_subset(set_a, set_b):
    return set_a.issubset(set_b)

# 6. Find students enrolled in either of two courses (union)
def students_either_course(course_a, course_b):
    return set(course_a) | set(course_b)

# 7. Find students enrolled in both courses (intersection)
def students_both_courses(course_a, course_b):
    return set(course_a) & set(course_b)

# 8. Find unique characters in a string
def unique_chars(text):
    return set(text)

# 9. Check whether two strings contain the same unique characters
def same_unique_chars(str1, str2):
    return set(str1) == set(str2)


if __name__ == "__main__":
    l1 = [1, 2, 2, 3, 4, 5]
    l2 = [3, 4, 5, 6, 7]

    s1 = {1, 2, 3}
    s2 = {1, 2, 3, 4, 5}

    course_a = {"Atharv", "Rohan", "Sneha"}
    course_b = {"Sneha", "Vikram", "Atharv"}

    print("1. Remove duplicates:", remove_duplicates_set(l1))
    print("2. Common elements:", common_elements(l1, l2))
    print("3. Unique elements (both lists):", unique_elements(l1, l2))
    print("4. In list1 but not list2:", difference_elements(l1, l2))
    print("5. Is s1 subset of s2?:", is_subset(s1, s2))
    print("6. Either course:", students_either_course(course_a, course_b))
    print("7. Both courses:", students_both_courses(course_a, course_b))
    print("8. Unique chars in 'banana':", unique_chars("banana"))
    print("9. Same unique chars ('listen', 'silent'):", same_unique_chars("listen", "silent"))