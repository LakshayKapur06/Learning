print("Hello!")
name = input("What is your name?")
print(f"Nice to meet you, {name}!") #Format or f-string use curly braces to insert variables into a string
print("How are you doing " + name) # String concatenation
print("IDK", name) # Multiple arguments
print("Hello, ", end =" ") # end parameter
# sep = " " decides what goes in the middle of the arguments, default is space
# \ is an escape character, it allows you to use characters that would otherwise be interpreted differently
name = name.strip().title() # strip() removes leading and trailing whitespace
name = name.capitalize() # capitalize() makes the first letter uppercase and the rest lowercase
# title() capitalizes the first letter of each word
first, last = name.split(" ") # split() splits a string into a list of substrings based on a delimiter, default is space
# Write python in terminal to make it work in interactive mode, it executes code immediately as you write it, like R or Matlab
x = input("Enter a number: ")
# input() always returns a string, so we need to convert it to an integer or float if we want to do math with it
x = int(x) # Convert string to integer
x = float(x) # Convert string to float
number = int(input("Enter a number: "))
round(number, 2) # round(number[, ndigits]) rounds a number to a specified number of decimal places, default is 0
print(f"{number:;}") # Format specifier, :; adds a comma as a thousands separator
print(f"{number:.2f}") # Format specifier, :.2f rounds the number to 2 decimal places

# Defining fxns 
def greet(name="World"): # Default parameter value
    print(f"Hello, {name}!")
# You can define and use your own main fxn to maintain order in your code, it's a common practice in Python 
# Scope works for variables similar to like it does in CPP, only variables defined in the same scope can be accessed, if a variable is defined in a function, it cannot be accessed outside of that function
def square(n):
    return n ** 2 # return statement ends the function and returns a value, if there is no return statement, the function returns None
a = int(input())
b = int(input())
if a > b:
    print("a is greater than b")
elif a < b:
    print("a is less than b")
else:    print("a is equal to b")
# if-elif-else statements are used for conditional branching, they allow you to execute different blocks of code based on different conditions
if a > b or a < b:
    print("a is not equal to b")
# and, or, not are logical operators used to combine conditional statements
if a % b == 0:
    print("a is divisible by b")
# % is the modulus operator, it returns the remainder of the division of a by b
# bool is a built-in data type that can only take the values True or False, it is often used in conditional statements and loops
is_raining = True
# match statement is a new feature in Python 3.10, it is similar to switch-case statements in other languages, it allows you to match a value against a series of patterns and execute code based on the first pattern that matches
match name:
    case "Alice" | "Tom": # You can use | to match multiple patterns in a single case
        print("Hello, Alice!")
    case "Bob":
        print("Hello, Bob!")
    case _:
        print("Hello, stranger!")
# Loops
for i in range(5): # range(start, stop, step) generates a sequence of numbers from start to stop with a step, default is start=0, step=1
    print(i)
# for loops are used to iterate over a sequence of numbers or items in a collection, they execute a block of code for each item in the sequence
for i in range(1, 10, 2):
    print(i)            
# while loops are used to execute a block of code as long as a condition is true, they are useful when you don't know how many times you need to execute the block of code
i = 0
while i < 5:        
    print(i)
    i += 1 # i = i + 1, this is called an increment, it is used to update the value of a variable in a loop
print("meow\n" * 3, end="")  # You can use the * operator to repeat a string a certain number of times and the end parameter to specify what goes at the end of the string, default is a newline character

#Lists are ordered, mutable, and allow duplicate elements, they are defined using square brackets []
my_list = [1, 2, 3, 4, 5]
my_list.append(6) # append() adds an element to the end of the list
my_list.insert(0, 0) # insert(index, element) inserts an element at a specific index in the list
my_list.remove(3) # remove(element) removes the first occurrence of an element from the list
my_list.pop() # pop() removes and returns the last element of the list, you can also specify an index to remove a specific element
my_list.pop(0) # pop(index) removes and returns the element at the specified index
my_list[0] # Accessing an element by index, indexing starts at 0
my_list[1:4] # Slicing a list, it returns a new list containing
for numbers in my_list: # You can use a for loop to iterate over the elements of a list
    print(numbers)


# Arrays are similar to lists but they can only contain elements of the same type, they are defined using the array module
import array
my_array = array.array('i', [1, 2, 3, 4, 5]) # 'i' is the type code for integers
my_array.append(6) # append() adds an element to the end of the array
my_array.insert(0, 0) # insert(index, element) inserts an element at a specific index in the array
my_array.remove(3) # remove(element) removes the first occurrence of an element from the array
my_array.pop() # pop() removes and returns the last element of the array, you can also specify an index to remove a specific element
my_array.pop(0) # pop(index) removes and returns the element at the specified index
my_array[0] # Accessing an element by index, indexing starts at 0
my_array[1:4] # Slicing an array, it returns a new array containing the specified range of elements

# len function returns the number of items in a list or array
len(my_list) # Returns the number of elements in the list  

# Dictionaries are unordered, mutable, and allow duplicate keys, they are defined using curly braces {} and consist of key-value pairs where indices can be of any immutable type (strings, numbers, tuples) and values can be of any type, they are accessed using keys instead of indices
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
my_dict["name"] # Accessing a value by key
my_dict["age"] = 31 # Updating a value by key
my_dict["country"] = "USA" # Adding a new key-value pair
del my_dict["city"] # Deleting a key-value pair by key
# It is like a table you can use it to store and retrieve data based on keys, it is often used to represent real-world objects and their attributes
print(my_dict) # Printing the entire dictionary but only the keys will be printed, if you want to print the values as well, you can use a for loop to iterate over the keys and access the values using the keys
for key in my_dict: # You can use a for loop to iterate over the keys of a dictionary
    print(key, my_dict[key], sep=",") # Accessing the value of a key using the key in square brackets
# None is a special value in Python that represents the absence of a value or a null value, it is often used to indicate that a variable has no value or that a function does not return anything
my_dict.get("name") # get(key) returns the value of the specified key, if the key does not exist, it returns None instead of raising an error like my_dict[key] would
my_dict.keys() # keys() returns a view object that displays a list of all the keys in the dictionary
my_dict.values() # values() returns a view object that displays a list of all the values in the dictionary
student = [
    {"name": "Alice", "age": 30, "city": "New York"},
    {"name": "Bob", "age": 25, "city": "Los Angeles"}
]
# A list of dictionaries, it is often used to represent a collection of objects with the same attributes
