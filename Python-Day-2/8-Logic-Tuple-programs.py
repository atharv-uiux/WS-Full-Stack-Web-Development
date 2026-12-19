# Logic-building programs (Tuple operations 1 to 8) in Python
# 1. Find the maximum and minimum tuple elements
def min_max_tuple(t):
    return min(t), max(t)

# 2. Count occurrences of an element
def count_occurrences(t, target):
    return t.count(target)

# 3. Find the index of a given element
def find_index(t, target):
    return t.index(target) if target in t else -1

# 4. Convert a tuple into a list and update an element
def update_tuple_via_list(t, index, new_value):
    lst = list(t)
    lst[index] = new_value
    return tuple(lst)

# 5. Find common elements between two tuples
def common_tuple_elements(t1, t2):
    return tuple(set(t1) & set(t2))

# 6. Concatenate two tuples
def concatenate_tuples(t1, t2):
    return t1 + t2

# 7. Remove duplicate values by converting through a set
def remove_tuple_duplicates(t):
    return tuple(set(t))

# 8. Find the sum of numeric tuple elements
def sum_numeric_tuple(t):
    return sum(x for x in t if isinstance(x, (int, float)) and not isinstance(x, bool))


if __name__ == "__main__":
    t1 = (10, 25, 5, 10, 40, 25, 15)
    t2 = (25, 40, 60, 70)
    mixed = (10, "hi", 20.5, True, 30)

    mn, mx = min_max_tuple(t1)
    print("1. Min & Max:", mn, mx)
    print("2. Count of 10:", count_occurrences(t1, 10))
    print("3. Index of 40:", find_index(t1, 40))
    print("4. Updated tuple:", update_tuple_via_list(t1, 2, 99))
    print("5. Common elements:", common_tuple_elements(t1, t2))
    print("6. Concatenated:", concatenate_tuples(t1, t2))
    print("7. Without duplicates:", remove_tuple_duplicates(t1))
    print("8. Sum of numeric elements:", sum_numeric_tuple(mixed))