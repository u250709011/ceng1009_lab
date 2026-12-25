# def divide(a, b):
#     try:
#         print("Program is starting")
#         result = a / b
#         print("The result is ", result)
#     except ZeroDivisionError:
#         print("You can not make zero division!")
#     print("Program is finished")
#
# divide(a=10 , b:4)
# divide(a=5 , b:5)
from unittest import result


# def readposint():
#     while True:
#         text = input("Enter a positive integer :")
#         try:
#             n=int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n, "is not a positive integer")
#         except ValueError:
#             print(text, "is not a positive integer")
# number= readposint()
# print("The number you entered:", number)



# def calculate(text):
#     parts= text.split()
#     if len(parts) == 3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#      a = float(parts[0])
#      b = float(parts[1])
#      if op == "+":
#         result = a + b
#      elif op == "-":
#         result = a - b
#      elif op == "*":
#         result = a * b
#      elif op == "/":
#         result = a / b
#      else:
#         return "Bilinmeyen işlem"
#     except ValueError:
#         return "Not a number"
#     except ZeroDivisionError:
#         return " You can not divide by zero"
#     return result
#
# while True:
#     text = input("Operation (To quit press q)")
#     if text == "q":
#         break
#     print(calculate(text))



#  def process(data, index):
#      try:
#          value = data[index]
#          result = 100 / value
#
#      except IndexError:
#          print("Index out of range")
#      except ZeroDivisionError:
#          print("you can't divide by zero")
#      else:
#          print("Result", result)
#      finally:
#          print("The process is done")
#
# nums = [4,0,5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)


# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
# def totalCost(prices, cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total = total + prices[item] * quantity
#         except ValueError:
#             print("Invalid cart item")
#         escept KeyError:
#             print("the key is not found")
#     return total
#
#  print("total cost is " , (prices, cart))