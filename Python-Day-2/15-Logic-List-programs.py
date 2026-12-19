# Logic-building programs (1 to 15) in Python
# 1. Find the largest number in a list
def find_largest(nums):
    largest = nums[0]
    for n in nums:
        if n > largest:
            largest = n
    return largest

# 2. Find the smallest number in a list
def find_smallest(nums):
    smallest = nums[0]
    for n in nums:
        if n < smallest:
            smallest = n
    return smallest

# 3. Calculate the sum and average of list elements
def sum_and_average(nums):
    total = 0
    for n in nums:
        total += n
    avg = total / len(nums) if nums else 0
    return total, avg

# 4. Find even and odd numbers from a list
def even_and_odd(nums):
    evens = [n for n in nums if n % 2 == 0]
    odds = [n for n in nums if n % 2 != 0]
    return evens, odds

# 5. Remove duplicate elements
def remove_duplicates(nums):
    unique = []
    for n in nums:
        if n not in unique:
            unique.append(n)
    return unique

# 6. Find the second-largest number
def second_largest(nums):
    first = second = float("-inf")
    for n in nums:
        if n > first:
            second = first
            first = n
        elif first > n > second:
            second = n
    return second

# 7. Reverse a list without using reverse()
def reverse_list(nums):
    reversed_nums = []
    for i in range(len(nums) - 1, -1, -1):
        reversed_nums.append(nums[i])
    return reversed_nums

# 8. Sort a list without using sort() (Bubble Sort)
def sort_list(nums):
    arr = nums[:]
    for i in range(len(arr)):
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# 9. Count the frequency of each element
def count_frequency(nums):
    freq = {}
    for n in nums:
        freq[n] = freq.get(n, 0) + 1
    return freq

# 10. Merge two lists
def merge_lists(a, b):
    return a + b

# 11. Find common elements between two lists
def common_elements(a, b):
    common = []
    for x in a:
        if x in b and x not in common:
            common.append(x)
    return common

# 12. Separate positive and negative numbers
def separate_pos_neg(nums):
    positive = [n for n in nums if n > 0]
    negative = [n for n in nums if n < 0]
    return positive, negative

# 13. Move all zeros to the end
def move_zeros_to_end(nums):
    non_zeros = [n for n in nums if n != 0]
    zeros = [0] * (len(nums) - len(non_zeros))
    return non_zeros + zeros

# 14. Find missing numbers in a sequence (1 to max_val)
def find_missing_numbers(nums):
    if not nums:
        return []
    full_set = set(range(min(nums), max(nums) + 1))
    return sorted(full_set - set(nums))

# 15. Find pairs whose sum equals a given target
def pair_sum(nums, target):
    seen = set()
    pairs = []
    for n in nums:
        complement = target - n
        if complement in seen:
            pairs.append((complement, n))
        seen.add(n)
    return pairs


if __name__ == "__main__":
    data = [10, 4, 25, 0, -3, 10, 7, 0, 14]
    a, b = [1, 2, 3, 4], [3, 4, 5, 6]
    seq = [1, 2, 4, 6, 7]

    print("1. Largest:", find_largest(data))
    print("2. Smallest:", find_smallest(data))
    print("3. Sum & Avg:", sum_and_average(data))
    print("4. Even & Odd:", even_and_odd(data))
    print("5. No Duplicates:", remove_duplicates(data))
    print("6. Second Largest:", second_largest(data))
    print("7. Reversed:", reverse_list(data))
    print("8. Sorted:", sort_list(data))
    print("9. Frequency:", count_frequency(data))
    print("10. Merged:", merge_lists(a, b))
    print("11. Common:", common_elements(a, b))
    print("12. Pos & Neg:", separate_pos_neg(data))
    print("13. Zeros at End:", move_zeros_to_end(data))
    print("14. Missing in Seq:", find_missing_numbers(seq))
    print("15. Pairs (sum=14):", pair_sum(data, 14))