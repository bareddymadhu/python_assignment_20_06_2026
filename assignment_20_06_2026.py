# 1.Implement a Python program that uses arithmetic operators (+, -, *, /, %, **) to calculate the area and perimeter of a rectangle, given its length and width as input.
length=int(input("Enter Length: "))
width=int(input("Enter Width: "))
area=length*width
print(f"AREA OF RECTANGLE IS {area}")
perimeter=2*(length+width)
print(f"PERIMETER OF RECTANGLE is {perimeter}")
# ...........
# Create a Python function that takes two numbers as input and uses comparison operators (>, <, ==, !=, >=, <=) to determine which number is larger, smaller, or if they are equal, then print out the results.
def compare_numbers(num1, num2):
    if num1 > num2:
        print(num1, "is greater than", num2)
    elif num1 < num2:
        print(num1, "is smaller than", num2)
    else:
        print("Both numbers are equal")

    print("\nComparison Results:")
    print(num1, ">", num2, ":", num1 > num2)
    print(num1, "<", num2, ":", num1 < num2)
    print(num1, "==", num2, ":", num1 == num2)
    print(num1, "!=", num2, ":", num1 != num2)
    print(num1, ">=", num2, ":", num1 >= num2)
    print(num1, "<=", num2, ":", num1 <= num2)


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

compare_numbers(num1,num2)

#3.Write a Python script that uses logical operators (and, or, not) to evaluate basic conditional statements, such as determining if a number is within a certain range or if a string matches a specific pattern.
# Logical Operators Example

number = int(input("Enter a number: "))
text = input("Enter a string: ")

# Using AND
if number >= 10 and number <= 50:
    print("The number is between 10 and 50.")
else:
    print("The number is not between 10 and 50.")

# Using OR
if text == "Python" or text == "python":
    print("The string matches Python.")
else:
    print("The string does not match.")

# Using NOT
if not(number < 0):
    print("The number is not negative.")
else:
    print("The number is negative.")
# 4. Use the assignment operator (=) and the augmented assignment operators (+=, -=, *=, /=, %=, **=) to update variable values in a Python program, demonstrating their differences and use cases.
# Assignment Operators Example

num = 10
print("Initial Value:", num)

num += 5
print("After += 5:", num)

num -= 3
print("After -= 3:", num)

num *= 2
print("After *= 2:", num)

num /= 4
print("After /= 4:", num)

num %= 3
print("After %= 3:", num)

num **= 2
print("After **= 2:", num)
# Develop a Python program that utilizes the identity operators (is, is not) and membership operators (in, not in) to check if two variables refer to the same object or if an element is present in a list or string.
# Identity Operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print("a is b:", a is b)
print("a is c:", a is c)
print("a is not c:", a is not c)

# Membership Operators
fruits = ["apple", "banana", "orange"]

fruit = input("Enter a fruit: ")

if fruit in fruits:
    print(fruit, "is present in the list.")
else:
    print(fruit, "is not present in the list.")

word = input("Enter a word: ")

if "Py" in word:
    print("'Py' is found in the word.")
else:
    print("'Py' is not found in the word.")

if "Java" not in word:
    print("'Java' is not present in the word.")
