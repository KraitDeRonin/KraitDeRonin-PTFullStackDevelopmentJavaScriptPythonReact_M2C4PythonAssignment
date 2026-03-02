#Exercise 1: Create a list, tuple, float, integer, decimal, and dictionary.

my_list = ['Red', 'White', 'Blue', 'Black', 'White']
my_tuple = ('IronMan', 'Spiderman','Capitan America')
my_float = 4.2
my_integer = 10
my_decimal = 3.14
my_dictionary = {0: 'Han', 1: 'Luke', 2: 'Leia'}

#Exercise 2: Round your float up.

import math
rounded_float = math.ceil(my_float)
print(f"Original float: {my_float}, Rounded up: {rounded_float}")

#Exercise 3: Get the square root of your float.

square_root = math.sqrt(my_float)
print(f"Original float: {my_float}, Square root: {square_root}")

#Exercise 4: Select the first element from your dictionary.

first_dict_element = my_dictionary[0]
print(f"Dictionary: {my_dictionary}, First element: {first_dict_element}")

#Exercise 5: Select the second element from your tuple.

second_tuple_element = my_tuple[1]
print(f"Tuple: {my_tuple}, Second element: {second_tuple_element}")

#Exercise 6: Add an element to the end of your list.

my_list.append('Green')
print(f"List after adding element: {my_list}")

#Exercise 7: Replace the first element in your list.

my_list[0] = 'Yellow'
print(f"List after replacing first element: {my_list}")

#Exercise 8: Sort your list alphabetically.

my_list.sort()
print(f"List after sorting: {my_list}")

#Exercise 9: Use reassignment to add an element to your tuple.

list_from_tuple = list(my_tuple)
list_from_tuple.append('Thor')
my_tuple = tuple(list_from_tuple)
print(f"Tuple after adding element via reassignment: {my_tuple}")
