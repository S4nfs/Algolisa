# 🍏 Errors & Exceptions handling

# Types of Errors & Exceptions 
    
#- SyntaxError
#- ValueError
#- TypeError
#- IndexError
#- KeyError
#- ZeroDivisionError
#- FileNotFoundError
#- Exception
#
def parse_qty(value):
    try:
        return int(value)
    except ValueError as error:
        return
       
# SyntaxError
try:
    eval("x === 5")
except SyntaxError as error:
    print("Caught a SyntaxError: invalid syntax", error)
 
# ValueError
entry = "two"
try:
    number = int(entry)
except ValueError:
    print("Caught a ValueError: entry must be an integer")

# TypeError
try:
    result = "2" + 2
except TypeError as error:
    print("Caught a TypeError: unsupported operand type(s) for +", error)

# Index Error
my_list = [1, 2, 3]
try:
    element = my_list[5]
except IndexError as error:
    print("Caught an IndexError: list index out of range", error)

# Key Error
my_dict = {"name": "Alice"}
try:
    age = my_dict["age"]
except KeyError:
    print("Caught a KeyError: 'age' key is missing")

# Zero Division Error

try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Caught a ZeroDivisionError: division by zero is not allowed", error)



# # Example of raising an exception when a condition is not met

slices = 18
dinners = 0
if dinners < 1:
    raise Exception("There must be at least one dinner")
    # lets put custome message
    # raise ValueError("At least one")
else:
    slice_each = slices/dinners

