
age = 25
has_license = True

print(age >= 18 and has_license)  # True
print(age < 18 or not has_license)  # False
print(not has_license)  # False

number = 12
username = "santhosh"
password = "1234"

print(number > 10 and number < 20)  # True
print(number < 10 or number > 20)  # False
print(not (number == 12))  # False
print(username == "santhosh" and password == "1234")  # True

print("======================================================")

age = 20
has_id = True
is_blocked = False

can_enter = age >= 18 and has_id and not is_blocked
print(can_enter)  # True

print("======================================================")

number = int(input("Enter age: "))
if number%2 == 0 and number > 0:
    print("The number is positive and even.");
else:
    print("The number is either negative or odd.");