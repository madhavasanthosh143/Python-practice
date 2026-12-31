# Python Operators Practice

# Arithmetic operators
number_a = 20
number_b = 3

print("Arithmetic Operators:")
print("Addition:", number_a + number_b)
print("Subtraction:", number_a - number_b)
print("Multiplication:", number_a * number_b)
print("Division:", number_a / number_b)
print("Floor Division:", number_a // number_b)
print("Modulus:", number_a % number_b)
print("Exponent:", number_a ** number_b)

# Comparison operators
print("\nComparison Operators:")
print("Equal:", number_a == number_b)
print("Not Equal:", number_a != number_b)
print("Greater:", number_a > number_b)
print("Less:", number_a < number_b)
print("Greater or Equal:", number_a >= number_b)
print("Less or Equal:", number_a <= number_b)

# Logical operators
age = 25
has_license = True

print("\nLogical Operators:")
print("Eligible to drive:", age >= 18 and has_license)
print("Not eligible:", age < 18 or not has_license)
print("Does not have a license:", not has_license)

# Assignment operators
score = 10
score += 5
print("\nAssignment Operators:")
print("Score after +=:", score)
score *= 2
print("Score after *=:", score)

# Membership operators
languages = ["Python", "Java", "C++"]
print("\nMembership Operators:")
print("Python is present:", "Python" in languages)
print("Ruby is absent:", "Ruby" not in languages)
