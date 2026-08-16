#Before swapping
num1 = int(input("Enter 1st number = "))
num2 = int(input("Enter 2nd number = "))

#after swapping
num1 = num1 + num2
num2 = num1 - num2
num1 = num1 - num2

print("After swapping :")
print("First number = ",num1)
print("Second number = ",num2)