# sentence = input("Please enter a sentence: ")
# sentence = sentence.lower()
#
# letter_counts = {}
#
# for char in sentence:
#     if char.isalpha():
#         if char in letter_counts:
#             letter_counts[char] = letter_counts[char] + 1
#         else:
#             letter_counts[char] = 1
#
# sorted_letters = sorted(letter_counts.keys())
#
# for letter in sorted_letters:
#     print(letter, letter_counts[letter])

# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
#
# # Create a new empty inventory
# new_inventory = {}
#
# # Add 10 strawberries
# add_fruit(new_inventory, 'strawberries', 10)
# # Test that 'strawberries' is in the inventory
# print('strawberries' in new_inventory)  # Expected: True
# # Test that the quantity of strawberries is 10
# print(new_inventory['strawberries'])  # Expected: 10
#
# # Add 25 more strawberries
# add_fruit(new_inventory, 'strawberries', 25)
# # Test that the quantity of strawberries is now 35 (10 + 25)
# print(new_inventory['strawberries'])  # Expected: 35
#
# # Add a fruit with no quantity (defaults to 0)
# add_fruit(new_inventory, 'bananas')
# # Test that 'bananas' has quantity 0
# print(new_inventory['bananas'])  # Expected: 0

# def translator(sentence):
#     pirate_dict = {
#         "sir": "matey",
#         "hotel": "fleabag inn",
#         "student": "swabbie",
#         "boy": "matey",
#         "madam": "proud beauty",
#         "professor": "foul blaggart",
#         "hello": "avast",
#         "students": "swabbies"
#     }
#
#     words = sentence.split()
#     translated_words = []
#
#     for word in words:
#         if word in pirate_dict:
#             translated_words.append(pirate_dict[word])
#         else:
#             translated_words.append(word)
#
#     return " ".join(translated_words)

# grades = {
#     "Ayşe": [85, 92, 78],
#     "Mehmet": [55, 61, 48],
#     "Zeynep": [90, 88, 95],
#     "Can": [70, 65, 80],
# }
#
#
# def average(scores):
#     if not scores:
#         return 0
#
#     total = 0
#     count = 0
#
#     for score in scores:
#         total += score
#         count += 1
#
#     return total / count
#
#
# # Example usage
# print(average(grades["Ayşe"]))  # 85.0

# grades = {
#     "Ayşe": [85, 92, 78],
#     "Mehmet": [55, 61, 48],
#     "Zeynep": [90, 88, 95],
#     "Can": [70, 65, 80],
# }
#
#
# def average(scores):
#     if not scores:
#         return 0
#
#     total = 0
#     count = 0
#
#     for score in scores:
#         total += score
#         count += 1
#
#     return total / count
#
#
# # Example usage
# print(average(grades["Ayşe"]))  # 85.0






