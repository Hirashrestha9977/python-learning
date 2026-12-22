import numbers

import numpy as np

# M = np.array([[2, 0], [0, 3]])   # your stretch matrix
# v = np.array([1, 1])

# print(M @ v)     # expect [2 3]

# a = np.array([[1, 2, 3, 4], [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
# b = np.array([[1, 2, 3 , 4], [5,6,7,8], [1,2,3,4]])
# print(a.shape)

# create an array of zeros with the same shape as a

# new_array = np.zeros([5,3])
# range_array = np.arange(0,20,3)
# linespace_array = np.linspace(1,7,7)
# print(new_array)
# print(range_array)
# print(linespace_array)
# print(np.ones((3, 1)))
# print(np.ones((1, 4)))
# print(np.ones((3, 1)) + np.ones((1, 4)))
# print(np.ones_like(np.array([[1, 2, 3], [4, 5, 6]])))
# print(np.eye(3))
# print(np.random.rand(3, 4))
# print(np.zeros_like(np.ndarray((3, 4, 2))))
# x = np.linspace(1, 2, 1)        # useful to evaluate function at lots of points
# f = np.sin(x)
# print(x)
# print(f)

# a = np.array([[1, 2, 3]])
# print(a)
# print(a.sum())
# print(a.min())
# print(a.max())

# def f(x, y):
#     return x + y * 2

# b = np.fromfunction(f, (2, 2), dtype=np.int_)
# c = np.fromfunction(f, (2, 2), dtype=np.float64)
# print(b * c)
# print(b @ c)

# a = np.floor(np.ones_like(np.array([[1, 2], [3, 4]])).reshape(2, 2))
# print(a)
# b = np.floor(np.arange(4).reshape(2, 2))
# print(b)
# print(np.vstack((a, b)))
# print(np.hstack((a, b)))

# def average(numbers):
#     return np.mean(numbers)

# def isEven(number):
#     return number % 2 == 0

# def celsius_to_fahrenheit(c):
#     return (c * 9/5) + 32

# def factorial(n):
#     if n < 0:
#         raise ValueError("Factorial is not defined for negative numbers.")
#     elif n == 0 or n == 1:
#         return 1
#     else:
#         return np.prod(np.arange(1, n + 1))


# print(factorial(5))  # Output: 120

# def count_words(text):
#     words = text.split()
#     return len(words)

# def reverse_string(s):
#     return s[::-1]

# def is_palindrome(s):
#     slen = len(s)
#     # mid = (slen - 1) / 2
#     # print(mid)
#     # if slen % 2 ==  0:
#     #     return "false123"
#     # else:
#     print(s[:slen])
#     print(s[-slen:][::-1])
#     return s[:slen] == s[-slen:][::-1]

# print(is_palindrome("abcxacba"))  # Output: True

# def count_vowels(s):
#     vowels = "aeiou"
#     return sum(1 for char in s.lower() if char in vowels)

# print(count_vowels("Helloaeiou World"))  # Output: 6

# def title_case(s):
#     words = s.split()
#     new_words = ""
#     for word in words:
#         word = word[0].upper() + word[1:]
#         new_words += word + " "
#     return new_words

# print(title_case("hello world! this is capital check"))  # Output: "Hello World"

# def find_max(numbers):
#     if len(numbers) == 0:
#         raise ValueError("The list is empty.")
#     elif len(numbers) == 1:
#         return numbers[0]
#     else:
#         max_num = numbers[0]
#         for num in numbers:
#             if num > max_num:
#                 max_num = num
#         return max_num

# print(find_max([3, -1, -4000, -100, -50, -9]))  # Output: 3

# def remove_duplicates(items):
#     new_items = []
#     for item in items:
#         if item in new_items:
#             continue
#         else:
#             new_items.append(item)
#     return new_items

# print(remove_duplicates([1, 2, 3, 2,5,5,5, 1, 4, 5]))  # Output: [1, 2, 3, 4, 5]

# def sum_of_evens(numbers):
#     sum = 0
#     for number in numbers:
#         if number % 2 == 0:
#             sum += number
#     return sum

# print(sum_of_evens([1, 2, 3, 4, 5, 6]))  # Output: 12

# def second_largest(numbers):
#     if len(numbers) < 2:
#         raise ValueError("List must contain at least two unique numbers.")

#     first = numbers[0]
#     second = float

#     for number in numbers:
#         if number > first:
#             second = first
#             first = number
#         elif first > number > second:
#             second = number

#     if second == float('-inf'):
#         raise ValueError("List must contain at least two unique numbers.")

#     return second

# print(second_largest([1,2,3,4,5,6,5,4,3,9,23,1,3]))

# def word_frequency(text):
#     new_dict = {}
#     for word in text.lower().split():
#         word = word.rstrip(".")
#         if word in new_dict:
#             new_dict[word] += 1
#         else:
#             new_dict[word] = 1
#     return new_dict

# print(word_frequency("my name is hira shrestha. Hira shrestha is given by my father. my father name is bkt."))

# def invert_dict(d):
#     new_dict = {}
#     for key, value in d.items():
#         new_dict[value] = key

#     return new_dict

# print(invert_dict({'my_name': 'hira', 'my_surname': 'shretha'}))

# def merge_dicts(a, b):
#     new_dict = a
#     for key in b.items():
#         print(key)
#         # new_dict[key] = value

#     # return new_dict

# print(merge_dicts({"ram":"friend", "shayam": "dost"}, {"day": "sunday", "day2": "monday"}))

# def fizzbuzz(n): #the classic exercise
#     three = 'fizz'
#     five = 'buzz'
#     for i in range(1,n + 1):
#         # print(i)
#         if i % 3 == 0 and i % 5 == 0:
#             print(three + five)
#         elif i % 3 == 0:
#             print(three)
#         elif i % 5 == 0:
#             print(five)
#         else:
#             print(i)


# fizzbuzz(20)

# def celsius_to_fahrenheit_table(start,end):
#     new_dict = {}
#     for value in range(start, end+1):
#         fahrenheit = value * 9 / 5 + 32
#         new_dict[value] = fahrenheit

#     return new_dict

# print(celsius_to_fahrenheit_table(1,5))

def grade_from_score(score): #returns "A", "B" and so on using if/elif
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 60:
        return "B+"
    elif score >= 50:
        return "B"
    elif score >= 30:
        return "C"
    else:
        return "F"


print(grade_from_score(30))