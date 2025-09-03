# 1. Write a Python program to sum all the items in a list.
import itertools
from random import sample, random

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Sum of list:", sum(numbers))
# 2. Write a Python program to multiply all the items in a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
product = 1
for n in numbers:
    product *= n
print("Product of list:", product)
# 3. Write a Python program to get the largest number from a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Largest number:", max(numbers))
# 4. Write a Python program to get the smallest number from a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Smallest number:", min(numbers))
# 5. Write a Python program to count the number of strings from a given list of strings. The string length is 2 or more and the first and last characters are the same.
sample_list = ["abc", "xyz", "aba", "1221"]
count = 0
for s in sample_list:
    if len(s) >=2 and s[0] == s[-1]:
        count += 1
print("Count of strings:", count)
# 6. Write a Python program to get a list, sorted in increasing order by the last element in each tuple from a given list of non-empty tuples.
list_01 = [(2,5), (1,2), (4,4), (2,3), (2,1)]
sorted_list = sorted(list_01, key=lambda x: x[-1])
print("Sorted list:", sorted_list)
# 7. Write a Python program to remove duplicates from a list.
list_02 = [1, 2, 2, 3, 4, 4, 5]
unique_list = []
for item in list_02:
    if item not in unique_list:
        unique_list.append(item)
print("List after removing duplicates:", unique_list)
# 8. Write a Python program to check if a list is empty or not
list_03 = []
if not list_03:
    print("The list is empty")
else:
    print("The list is not empty")
# 9. Write a Python program to clone or copy a list.
list_04 = [1, 2, 3, 4, 5]
copy_list= list_04.copy()
print("Original list:", list_04)
print("Copy list:", copy_list)
# 10. Write a Python program to find the list of words that are longer than n from a given list of words.
words = ["hello", "hi", "world", "python"]
n = 3
result = []
for w in words:
    if len(w) > n:
        result.append(w)
print(f"Words longer than {n}:", result)
# 11. Write a Python function that takes two lists and returns True if they have at least one common member.
list_04 = [1, 2, 3, 4, 5]
list_05 = [5, 6, 7, 8, 9]
common = False
for item in list_04:
    if item in list_05:
        common = True
        break
print("Two lists have common member?", common)
# 12. Write a Python program to print a specified list after removing the 0th, 4th and 5th elements.
list_06 = ["Red", "Green", "White", "Black", "Pink", "Yellow"]
result = []
for i in range(len(list_06)):
    if i not in (0, 4, 5):
        result.append(list_06[i])
print("After removing elements:", result)
# 13. Write a Python program to generate a 3*4*6 3D array whose each element is *.
array_3d = [[["*" for col in range(6)] for col in range(4)] for row in range(3)]
print("3D array:", array_3d)
# 14. Write a Python program to print the numbers of a specified list after removing even numbers from it.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = []
for num in numbers:
    if num % 2 != 0:
        result.append(num)
print("After removing even numbers:", result)
# 15. Write a Python program to shuffle and print a specified list.
list_04 = [1, 2, 3, 4, 5]
shuffled = sample(list_04, k=len(list_04))
print("Shuffled list:", shuffled)
# 16. Write a Python program to generate and print a list of the first and last 5 elements where the values are square numbers between 1 and 30 (both included).
squares = [i ** 2 for i in range(1,31)]
result = squares[:5] + squares[-5:]
print("First and last 5 square numbers between 1 and 30:", result)
# 17. Write a Python program to check if each number is prime in a given list of numbers. Return True if all numbers are prime otherwise False.
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
sample_1 = [0, 3, 4, 7, 9]
sample_2 = [3, 5, 7, 13]
sample_3 = [1, 5, 3]
print(sample_1, "→", all(is_prime(x) for x in sample_1))
print(sample_2, "→", all(is_prime(x) for x in sample_2))
print(sample_3, "→", all(is_prime(x) for x in sample_3))
# 18. Write a Python program to generate all permutations of a list in Python.
list_04 = [1, 2, 3, 4, 5]
perms = list(itertools.permutations(list_04))
print("All permutations:", perms)
# 19. Write a Python program to calculate the difference between the two lists.
list_04 = [1, 2, 3, 4, 5]
list_05 = [5, 6, 7, 8, 9]
diff_01 = [x for x in list_04 if x not in list_05]
diff_02 = [x for x in list_05 if x not in list_04]
print("Differences (list_04 - list_05):", diff_01)
print("Differences (list_05 - list_04):", diff_02)
# 20. Write a Python program to access the index of a list.
list_07 = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
for index, value in enumerate(list_07):
    print(f"Index: {index} → Value: {value}")
# 21. Write a Python program to convert a list of characters into a string.
chars = ["h", "e", "l", "l", "o"]
string = "".join(chars)
print("String:", string)
# 22. Write a Python program to find the index of an item in a specified list.
list_04 = [1, 2, 3, 4, 5]
item = 3
index = list_04.index(item)
print(f"Index of {item}:", index)
# 23. Write a Python program to flatten a shallow list.
shallow_list = [[1, 2], [3, 4], [5, 6]]
flat_list = [item for sublist in shallow_list for item in sublist]
print("Flattened list:", flat_list)
# 24. Write a Python program to append a list to the second list.
list_04 = [1, 2, 3, 4, 5]
list_05 = [5, 6, 7, 8, 9]
list_04.extend(list_05)
print("Combined list:", list_04)
# 25. Write a Python program to select an item randomly from a list.
import random

list_04 = [1, 2, 3, 4, 5]
item = random.choice(list_04)
print("Randomly selected item:", item)
# 26. Write a Python program to check whether two lists are circularly identical.
list_04 = [1, 2, 3, 4, 5]
list_05 = [5, 6, 7, 8, 9]
circularly_identical = (len(list_04) == len(list_05) and any(list_04 == list_05[i:] +list_05[:i] for i in range(len(list_05))))
print("Circularly identical?", circularly_identical)
# 27. Write a Python program to find the second smallest number in a list.
list_04 = [1, 2, 3, 4, 5]
uniq = []
for x in list_04:
    if x not in uniq:
        uniq.append(x)
uniq.sort()
if len(uniq) >= 2:
    print("Second smallest:", uniq[1])
else:
    print("Not enough distinct values.")
# 28. Write a Python program to find the second largest number in a list.
list_04 = [1, 2, 3, 4, 5]
uniq = []
for x in list_04:
    if x not in uniq:
        uniq.append(x)
uniq.sort(reverse=True)
if len(uniq) >= 2:
    print("Second largest:", uniq[1])
else:
    print("Not enough distinct values.")
# 29. Write a Python program to get unique values from a list
list_02 = [1, 2, 2, 3, 4, 4, 5]
unique_values = []
for x in list_02:
    if x not in unique_values:
        unique_values.append(x)
print("Unique values:", unique_values)
# 30. Write a Python program to get the frequency of elements in a list.
list_08 = ['a', 'b', 'a', 'c', 'b', 'a']
freq = {}
for x in list_08:
    if x in freq:
        freq[x] += 1
    else:
        freq[x] = 1
print("Frequencies:", freq)
# 31. Write a Python program to count the number of elements in a list within a specified range.
list_09 = [1, 5, 7, 9, 2, 4, 6, 8]
low, high = 3, 7
count = 0
for x in list_09:
    if low <= x <= high:
        count += 1
print(f"Count in range [{low}, {high}]:", count)
# 32. Write a Python program to check whether a list contains a sublist.
list_04 = [1, 2, 3, 4, 5]
sub = [6, 7]
contains = False
for i in range(len(list_04) - len(sub) + 1):
    if list_04[i:i+len(sub)] == sub:
        contains = True
        break
print("Contains sublist?", contains)
# 33. Write a Python program to generate all sublists of a list.
list_04 = [1, 2, 3, 4, 5]
sublist = []
for i in range(len(list_04)+1):
    for j in range(i):
        sublist.append(list_04[j:i])
print("All sublists:", sublist)
# 34. Write a Python program that uses the Sieve of Eratosthenes method to compute prime numbers up to a specified number.
n = 30
primes = []
sieve = [True] * (n+1)
for p in range(2, n+1):
    if sieve[p]:
        primes.append(p)
        for i in range(p*p, n+1, p):
            sieve[i] = False
print("Primes up to", n, ":", primes)
# 35. Write a Python program to create a list by concatenating a given list with a range from 1 to n.
list_10 = ['p', 'q']
n = 5
result = []
for i in range(1, n+1):
    for s in list_10:
        result.append(s + str(i))
print("Concatenated list:", result)
# 36. Write a Python program to get a variable with an identification number or string.
x = 100
print("ID of variable x:", id(x))
s = "hello"
print("ID of variable s:", id(s))
# 37. Write a Python program to find common items in two lists.
list_04 = [1, 2, 3, 4, 5]
list_05 = [5, 6, 7, 8, 9]
common = []
for item in list_04:
    if item in list_05:
        common.append(item)
print("Common items:", common)
# 38. Write a Python program to change the position of every n-th value to the (n+1)th in a list.
list_04 = [1, 2, 3, 4, 5]
for i in range(0, len(list_04)-1, 2):
    list_04[i], list_04[i+1] = list_04[i+1], list_04[i]
print("After swapping:", list_04)
# 39. Write a Python program to convert a list of multiple integers into a single integer.
list_11 = [11, 33, 50]
num1 = int("".join(str(x) for x in list_11))
print("Single integer:", num1)
# 40. Write a Python program to split a list based on the first character of a word.
words1 = ["apple", "banana", "apricot", "cherry", "blueberry"]
groups = {}
for w in words1:
    first = w[0]
    groups.setdefault(first, []).append(w)
print("Grouped by first char:", groups)
# 41. Write a Python program to create multiple lists.
list_04, list_05, list_06 = [1, 2, 3, 4, 5], [5, 6, 7, 8, 9], ["Red", "Green", "White", "Black", "Pink", "Yellow"]
print("Three lists:", list_04, list_05, list_06)
# 42. Write a Python program to find missing and additional values in two lists.
list_12 = ['a', 'b', 'c', 'd', 'e', 'f']
list_13 = ['d', 'e', 'f', 'g', 'h']
missing = [x for x in list_12 if x not in list_13]
additional = [x for x in list_13 if x not in list_12]
print("Missing values in second list:", missing)
print("Additional values in second list:", additional)
# 43. Write a Python program to split a list into different variables.
list_04 = [1, 2, 3, 4, 5]
a, b, c, d, e = list_04
print("a:",a, "b:",b, "c:",c, "d:",d, "e:",e)
# 44. Write a Python program to generate groups of five consecutive numbers in a list.
groups1 = []
for i in range(1, 21, 5):
    groups1.append(list(range(i, i+5)))
print("Groups of five:", groups1)
# 45. Write a Python program to convert a pair of values into a sorted unique array.
list_01 = [(2,5), (1,2), (4,4), (2,3), (2,1)]
result = sorted(set(x for list_01 in list_01 for x in list_01))
print("Sorted unique aray:", result)
# 46. Write a Python program to select the odd items from a list.
list_14 = [10, 11, 12, 13, 14, 15]
odd_items = [x for x in list_14 if x % 2 != 0]
print("Odd items:", odd_items)
# 47. Write a Python program to insert an element before each element of a list.
list_04 = [1, 2, 3, 4, 5]
new_list = []
for x in list_04:
    new_list.append(0)
    new_list.append(x)
print("List after insertion:", new_list)
# 48. Write a Python program to print nested lists (each list on a new line) using the print() function.
nested_list = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print("Nested list:")
for sub in nested_list:
    print(sub)
# 49. Write a Python program to convert a list to a list of dictionaries.
color_names = ["Black", "Red", "Maroon", "Yellow"]
color_codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]
result = []
for name, code in zip(color_names, color_codes):
    result.append({"color_name": name, "color_code": code})
print("List of dictionaries:", result)
# 50. Write a Python program to sort a list of nested dictionaries.
students = [{"name": "John", "age": 20}, {"name": "Emma", "age": 18}, {"name": "Bob", "age": 22}]
sorted_list1 = sorted(students, key=lambda x: x["age"])
print("Sorted by age:", sorted_list1)
# 51. Write a Python program to split a list every Nth element.
list_07 = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
N = 3
result = [list_07[i::N] for i in range(N)]
print("Split list:", result)
# 52. Write a Python program to compute the difference between two lists.
color_1 = ["red", "orange", "green", "blue", "white"]
color_2 = ["black", "yellow", "green", "blue"]
diff_03 = [c for c in color_1 if c not in color_2]
diff_04 = [c for c in color_2 if c not in color_1]
print("Color_01 - Color_02:", diff_03)
print("Color_02 - Color_01:", diff_04)
# 53. Write a Python program to create a list with infinite elements.
infinite_list = itertools.count(1)
print("First 10 elements from infinite list:", list(itertools.islice(infinite_list, 10)))
# 54. Write a Python program to concatenate elements of a list.
words2 = ["Hello", "Viet", "Nam"]
result = " ".join(words2)
print("Concatenated string:", result)
# 55. Write a Python program to remove key-value pairs from a list of dictionaries.
list_15 = [{'a': 1, 'b': 2}, {'c': 3, 'd': 4}]
for d in list_15:
    d.clear()
print("After removing key-value pairs:", list_15)
# 56. Write a Python program to convert a string to a list.
s = "Python"
lst = list(s)
print("List from string:", lst)
# 57. Write a Python program to check if all items in a given list of strings are equal to a given string.
words2 = ["Hello", "Viet", "Nam"]
target = "Hello"
check = all(x == target for x in words2)
print("All items equal to 'Hello'?", check)
# 58. Write a Python program to replace the last element in a list with another list.
lst1 = [1, 3, 5, 7, 9, 10]
lst2 = [2, 4, 6, 8]
lst1 = lst1[:-1] + lst2
print("After replacement:", lst1)
# 59. Write a Python program to check whether the n-th element exists in a given list.
list_04 = [1, 2, 3, 4, 5]
m = 3
if 0 <= m < len(list_04):
    print(f"Element at index {m} exists:", list_04[m])
else:
    print("Index out of range")
# 60. Write a Python program to find a tuple, the smallest second index value from a list of tuples.
list_01 = [(2,5), (1,2), (4,4), (2,3), (2,1)]
result = min(list_01, key=lambda x: x[1])
print("Tuple with smallest second value:", result)
# 61. Write a Python program to create a list of empty dictionaries.
a = 5
lst3 = [{} for _ in range(a)]
print("List of empty dictionaries:", lst3)
# 62. Write a Python program to print a list of space-separated elements.
list_04 = [1, 2, 3, 4, 5]
print("Space-separated list:", *list_04)
# 63. Write a Python program to insert a given string at the beginning of all items in a list.
list_04 = [1, 2, 3, 4, 5]
string = "emp"
result = [string + str(x) for x in list_04]
print("Modified list:", result)
# 64. Write a Python program to iterate over two lists simultaneously.
lst4 = [1, 2, 3]
lst5 = ['a', 'b', 'c']
for x, y in zip(lst4, lst5):
    print(x, y)
# 65. Write a Python program to move all zero digits to the end of a given list of numbers.
lst6 = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
non_zero = [x for x in lst6 if x != 0]
zeros = [x for x in lst6 if x == 0]
result = non_zero + zeros
print("After moving zeros:", result)
# 66. Write a Python program to find the list in a list of lists whose sum of elements is the highest.
nested_list = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
result = max(nested_list, key=sum)
print("List with highest sum:", result)
# 67. Write a Python program to find all the values in a list that are greater than a specified number.
lst7 = [1, 5, 8, 10, 3, 7]
num2 = 5
result = [x for x in lst7 if x > num2]
print("Values greater than", num2, ":", result)
# 68. Write a Python program to extend a list without appending.
list_04 = [1, 2, 3, 4, 5]
list_05 = [5, 6, 7, 8, 9]
result = list_05 + list_04
print("Extended list:", result)
# 69. Write a Python program to remove duplicates from a list of lists.
lst8 = [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]]
new_list1 = []
for sub in lst8:
    if sub not in new_list1:
        new_list1.append(sub)
print("New list:", new_list1)
# 70. Write a Python program to find items starting with a specific character from a list.
lst9 = ['abcd', 'abc', 'bcd', 'bkie', 'cder', 'cdsw', 'sdfsd', 'dagfa', 'acjd']
def find_starting_with(char):
    return [x for x in lst9 if x.startswith(char)]
print("Items start with a:", find_starting_with('a'))
print("Items start with d:", find_starting_with('d'))
print("Items start with w:", find_starting_with('w'))
# 71. Write a Python program to check whether all dictionaries in a list are empty or not.
lst10 = [{}, {}, {}]
lst11 = [{1, 2}, {}, {}]
print("All dicts empty in lst10?", all(not d for d in lst10))
print("All dicts empty in lst11?", all(not d for d in lst11))
# 72. Write a Python program to flatten a given nested list structure.
nested = [0, 10, [20, 30], 40, 50, [60, 70, 80], [90, 100, 110, 120]]
flat = []
for item in nested:
    if isinstance(item, list):
        flat.extend(item)
    else:
        flat.append(item)
print("Flatten list:", flat)
# 73. Write a Python program to remove consecutive (following each other continuously) duplicates (elements) from a given list.
lst12 = [0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]
result = []
for x in lst12:
    if not result or x != result[-1]:
        result.append(x)
print("After removing consecutive duplicates:", result)
# 74. Write a Python program to pack consecutive duplicates of a given list of elements into sublists.
lst12 = [0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]
packed = []
for x in lst12:
    if not packed or packed[-1][0] != x:
        packed.append([x])
    else:
        packed[-1].append(x)
print("After packing:", packed)
# 75. Write a Python program to create a list reflecting the run-length encoding from a given list of integers or a given list of characters.
# for list
lst13 = [1, 1, 2, 3, 4, 4.3, 5, 1]
rle_list = []
for x in lst13:
    if not rle_list or rle_list[-1][1] != x:
        rle_list.append([1, x])
    else:
        rle_list[-1][0] += 1
print("RLE of list:", rle_list)
# for string
s = "automatically"
rle_list = []
for ch in s:
    if not rle_list or rle_list[-1][1] != ch:
        rle_list.append([1, ch])
    else:
        rle_list[-1][0] += 1
print("RLE of string:", rle_list)
# 76. Write a Python program to create a list reflecting the modified run-length encoding from a given list of integers or a given list of characters.
# for list
lst14 = [1, 1, 2, 3, 4, 4, 5, 1]
out = []
for x in lst14:
    if not out or (isinstance(out[-1], list) and out[-1][1] != x) or (not isinstance(out[-1], list) and out[-1] != x):
        if out and ((isinstance(out[-1], list) and out[-1][0] == 1) or (not isinstance(out[-1], list))):
            pass
        out.append(x)
    else:
        if isinstance(out[-1], list):
            out[-1][0] += 1
        else:
            out[-1] = [2, out[-1]]
print("Modified RLE (list):", out)
# for string
s = "automatically"
out_s = []
for ch in s:
    if not out_s or (isinstance(out_s[-1], list) and out_s[-1][1] != ch) or (not isinstance(out_s[-1], list) and out_s[-1] != ch):
        out_s.append(ch)
    else:
        if isinstance(out_s[-1], list):
            out_s[-1][0] += 1
        else:
            out_s[-1] = [2, out_s[-1]]
print("Modified RLE (string):", out_s)
# 77. Write a Python program to decode a run-length message.
encoded = [[2, 1], 2, 3, [2, 4], 5, 1]
decoded = []
for item in encoded:
    if isinstance(item, list) and len(item) == 2:
        count, value = item
        decoded.extend([value] * count)
    else:
        decoded.append(item)
print("Decoded list:", decoded)
# 78. Write a Python program to split a given list into two parts where the length of the first part of the list is given.
lst14 = [1, 1, 2, 3, 4, 4, 5, 1]
first_len = 3
part1 = lst14[:first_len]
part2 = lst14[first_len:]
print("Length of the first part of the list:", first_len)
print("Splited the said list into two parts:")
print((part1, part2))
# 79. Write a Python program to remove the K'th element from a given list, and print the updated list.
lst14 = [1, 1, 2, 3, 4, 4, 5, 1]
k = 3
if 1 <= k >= len(lst14):
    del lst14[k-1]
print("After removing an element at the K'th position of the said list:", lst14)
# 80. Write a Python program to insert an element at a specified position into a given list.
lst14 = [1, 1, 2, 3, 4, 4, 5, 1]
k = 3
value = 12
if 1 <= k <= len(lst14)+1:
    lst.insert(k-1, value)
print("After removing an element at the K'th position of the said list:", lst14)
# 81. Write a Python program to extract a given number of randomly selected elements from a given list.
lst14 = [1, 1, 2, 3, 4, 4, 5, 1]
k = 3
picked = random.sample(lst14, k)
print(f"Selected {k} random numbers ò the above ist:")
print(picked)
# 82. Write a Python program to generate combinations of n distinct objects taken from the elements of a given list.
lst15 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
b = 2
print("Original list:", lst, f"Combinations of {n} distinct objects:")
for comb in itertools.combinations(lst15, b):
    print(list(comb), end="")
print()
# 83. Write a Python program to round every number in a given list of numbers and print the total sum multiplied by the length of the list.
num3 = [22.4, 4.0, -16.22, -9.1, 11.0, -12.22, 14.2, -5.2, 17.5]
rounded = [round(x) for x in num3]
result = sum(rounded) * len(num3)
print("Result:", result)
# 84. Write a Python program to round the numbers in a given list, print the minimum and maximum numbers and multiply the numbers by 5. Print the unique numbers in ascending order separated by space.
num4 = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
rounded = [round(x) for x in num4]
print("Minimum value:", min(rounded))
print("Maximum value:", max(rounded))
# 85. Write a Python program to create a multidimensional list (lists of lists) with zeros.
rows, cols = 3, 2
matrix = [[0 for _ in range(cols)] for _ in range(rows)]
print("Multidimensional list:", matrix)
# 86. Write a Python program to create a 3X3 grid with numbers.
grid = [[1, 2, 3] for _ in range(3)]
print("3X3 grid with numbers:", grid)
# 87. Write a Python program to read a matrix from the console and print the sum for each column. As input from the user, accept matrix rows, columns, and elements separated by a space (each row).
rows1 = int(input("Input rows: "))
cols1 = int(input("Input columns: "))
matrix = []
for i in range(rows1):
    row2 = list(map(int, input(f"Row {i+1}: ").split()))
    matrix.append(row2)
col_sums = [0] * cols1
for r in matrix:
    for j in range(cols1):
        col_sums[j] += r[j]
print("Sum for each column:", *col_sums)
# 88. Write a Python program to read a square matrix from the console and print the sum of the matrix's primary diagonal. Accept the size of the square matrix and elements for each column separated with a space (for every row) as input from the user.
c = int(input("Input the size of the matrix: "))
matrix = []
for i in range(c):
    row3 = list(map(int, input().split()))
    matrix.append(row3)
diag_sum = 0
for i in range(c):
    diag_sum += matrix[i][i]
print("Sum of matrix primary diagonal:")
print(diag_sum)
# 89. Write a Python program to Zip two given lists of lists.
lst16 = [[1, 3], [5, 7], [9, 11]]
lst17 = [[2, 4], [6, 8], [10, 12, 14]]
zipped = [a + b for a, b in zip(lst16, lst17)]
print("Original lists:")
print(lst16)
print(lst17)
print("Zipped list:", zipped)
# 90. Write a Python program to count the number of lists in a given list of lists.
lst16 = [[1, 3], [5, 7], [9, 11]]
lst18 = [[2, 4], [[6, 8], [4, 5, 8]], [10, 12, 14]]
count1 = sum(isinstance(i, list) for i in lst16)
count2 = sum(isinstance(i, list) for i in lst18)
print("Original list:", lst16)
print("Number of lists in said list of lists:", count1)
print("Original list:", lst18)
print("Number of lists in said list of lists:", count2)
# 91. Write a Python program to find a list with maximum and minimum lengths.
lists1 = [[0], [1, 3], [5, 7], [9, 11], [13, 15, 17]]
lists2 = [[0], [1, 3], [5, 7], [9, 11], [3, 5, 7]]
lists3 = [[12], [1, 3], [1, 34, 5, 7], [9, 11], [3, 5, 7]]
def min_max_list(lst):
    max_list = max(lst, key=len)
    min_list = min(lst, key=len)
    return (len(max_list), max_list), (len(min_list), min_list)
print("Original list:", lists1)
print("List with maximum length of lists:", min_max_list(lists1)[0])
print("List with minimum length of lists:", min_max_list(lists1)[1])

print("\nOriginal list:", lists2)
print("List with maximum length of lists:", min_max_list(lists2)[0])
print("List with minimum length of lists:", min_max_list(lists2)[1])

print("\nOriginal list:", lists3)
print("List with maximum length of lists:", min_max_list(lists3)[0])
print("List with minimum length of lists:", min_max_list(lists3)[1])
# 92. Write a Python program to check if a nested list is a subset of another nested list.
def is_subset(lists4, lists5):
    return all(item in lists4 for item in lists5)
lists6= [[1, 3], [5, 7], [9, 11], [13, 15, 17]]
lists7 = [[1, 3], [13, 15, 17]]
print("Original list:", lists6)
print(lists7)
print("If the one of the said list is a subset of another.:", is_subset(lists6, lists7))

lists8 = [[[1, 2], [2, 3]], [[3, 4], [5, 6]]]
lists9 = [[[3, 4], [5, 6]]]
print("\nOriginal list:", lists8)
print(lists9)
print("If the one of the said list is a subset of another.:", is_subset(lists8, lists9))

lists10 = [[[1, 2], [2, 3]], [[3, 4], [5, 7]]]
lists11 = [[[3, 4], [5, 6]]]
print("\nOriginal list:", lists10)
print(lists11)
print("If the one of the said list is a subset of another.:", is_subset(lists10, lists11))
# 93. Write a Python program to count the number of sublists that contain a particular element.
lists12 = [[1, 3], [5, 7], [1, 11], [1, 15, 7]]
count_1 = sum(1 for sub in lists12 if 1 in sub)
count_7 = sum(1 for sub in lists12 if 7 in sub)
print("Count 1 in the said list:", count_1)
print("Count 7 in the said list:", count_7)

lists13 = [['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']]
count_A = sum(1 for sub in lists13 if 'A' in sub)
count_E = sum(1 for sub in lists13 if 'E' in sub)
print("Count 'A' in the said list:", count_A)
print("Count 'E' in the said list:", count_E)
# 94. Write a Python program to count the number of unique sublists within a given list.
lists14 = [[1, 3], [5, 7], [1, 3], [13, 15, 17], [5, 7], [9, 11]]
counts = {}
for sub in lists14:
    key = tuple(sub)
    counts[key] = counts.get(key, 0) + 1
print("Number of unique lists of the said list:", counts)

lists15 = [['green', 'orange'], ['black'], ['green', 'orange'], ['white']]
counts2 = {}
for sub in lists15:
    key = tuple(sub)
    counts2[key] = counts2.get(key, 0) + 1
print("Number of unique lists of the said list:", counts2)
# 95. Write a Python program to sort each sublist of strings in a given list of lists.
lsts1 = [[2], [0], [1, 3], [0, 7], [9, 11], [13, 15, 17]]
sorted_lst = sorted(lsts1, key=lambda x: (len(x), x))
print("Sort the list of lists by length and value:", sorted_lst)
# 96. Write a Python program to sort a given list of lists by length and value.
lsts1 = [[2], [0], [1, 3], [0, 7], [9, 11], [13, 15, 17]]
sorted_lst = sorted(lsts1, key=lambda x: (len(x), x))
print("Sort the list of lists by length and value:", sorted_lst)
# 97. Write a Python program to remove sublists from a given list of lists that contain an element outside a given range.
lsts2 = [[2], [0], [1, 2, 3], [0, 1, 2, 3, 6, 7], [9, 11], [13, 14, 15, 17]]
low, high = 10, 20
result = [sub for sub in lsts2 if all(low <= x <= high for x in sub)]
print("After removing sublists outside the given range:", result)
# 98. Write a Python program to scramble the letters of a string in a given list.
lsts3 = ['Python', 'list', 'exercises', 'practice', 'solution']
scrambled = []
for word in lsts3:
    chars = list(word)
    random.shuffle(chars)
    scrambled.append("".join(chars))
print("After scrambling the letters:", scrambled)
# 99. Write a Python program to find the maximum and minimum values in a given heterogeneous list.
lsts4 = ['Python', 3, 2, 4, 5, 'version']
num5 = [x for x in lsts4 if isinstance(x, (int, float))]
result = (max(num5), min(num5))
print("Maximum and Minimum values in the said list:", result)
# 100. Write a Python program to extract common index elements from more than one given list.
lsts5 = [1, 1, 3, 4, 5, 6, 7]
lsts6 = [0, 1, 2, 3, 4, 5, 7]
lsts7 = [0, 1, 2, 3, 4, 5, 7]
common = [lsts5[i] for i in range(len(lsts5)) if lsts5[i] == lsts6[i] == lsts7[i]]
print("Common index elements of the said lists:", common)
# 101. Write a Python program to sort a given matrix in ascending order according to the sum of its rows.
matrix1 = [[1, 2, 3], [2, 4, 5], [1, 1, 1]]
sorted_matrix1 = sorted(matrix1, key=sum)
print("Sort the said matrix in ascending order according to the sum of its rows", sorted_matrix1)

matrix2 = [[1, 2, 3], [-2, 4, -5], [1, -1, 1]]
sorted_matrix2 = sorted(matrix2, key=sum)
print("Sort the said matrix in ascending order according to the sum of its rows", sorted_matrix2)
# 102. Write a Python program to extract specified size of strings from a give list of string values.
lsts3 = ['Python', 'list', 'exercises', 'practice', 'solution']
a1 = 8
print("Length of the string to extract:", a1)
result = [s for s in lsts3 if len(s.strip()) == a1]
print("After extracting strings of specified length from the said list:", result)
# 103. Write a Python program to extract specified number of elements from a given list, which follows each other continuously.
def extract_consecutive(lst, k):
    return list({x for i, x in enumerate(lst[:-k+1]) if all(lst[i+j] == x for j in range(k))})
lsts8 = [1, 1, 3, 4, 4, 5, 6, 7]
print("Extract 2 number of elements from the said list which follows each other continuously:", extract_consecutive(lsts8, 2))

lsts9 = [0, 1, 2, 3, 4, 4, 4, 4, 5, 7]
print("Extract 4 number of elements from the said list which follows each other continuously:", extract_consecutive(lsts9, 4))
# 104. Write a Python program to find the difference between consecutive numbers in a given list.
def consecutive_diff(lst):
    return [lst[i+1] - lst[i] for i in range(len(lst)-1)]
lsts8 = [1, 1, 3, 4, 4, 5, 6, 7]
lsts10 = [4, 5, 8, 9, 6, 10]
print("Difference between consecutive numbers of the said list:", consecutive_diff(lsts8))
print("Difference between consecutive numbers of the said list:", consecutive_diff(lsts10))
# 105. Write a Python program to compute average of two given lists.
lsts8 = [1, 1, 3, 4, 4, 5, 6, 7]
lsts11 = [0, 1, 2, 3, 4, 4, 5, 7, 8]
combined = lsts8 + lsts11
average = sum(combined) / len(combined)
print("Average of two lists:", average)