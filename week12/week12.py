# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1, 2, 3, 4,]
# b = ["Red", "Yellow", "Green", "Blue",]
# combine_lists(a, b)

# def print_common_elements(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a=[1,2,3,4,5]
# b=[4,5,6,7,8,9]
# print_common_elements(a,b)

# def check_palindrome(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0, elem)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a=[1,2,3,2,1]
# b=[4,5,6]
# check_palindrome(a)
# check_palindrome(b)

# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#            if second == None or elem > second:
#                second = elem
#
#     return second
# a = [10,3,8,10,2]
# print(second_largest(a))

# def filter_range(a_list):
#     result = []
#     for i in a_list:
#         if 10 <= i <= 50:
#             result.append(i)
#     return result
#
# a = [5,10,15,20,25,50,51,33,8]
# print(filter_range(a))

# def interleaveStrings(str1, str2):
#     result = ""
#     for i in range(len(string1)):
#         result += string1[i] + string2[i]
#     return result
#
# print(interleaveStrings("CAT", "DOG"))

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
# print(isStrong(145))

# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: ", passed)
# print("Failed: ", failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("Avarage:", total / count)

# def modify(x, numbers):
# x += 5
# numbers[0] = x
# numbers.append(x * 2)
# return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)