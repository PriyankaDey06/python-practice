num = int(input("Enter number = "))

hundreds = num // 100
tens = (num // 10) % 10
units_digit = num % 10

print("Number of three digits :")
print("Hundreds digit= ",hundreds)
print("Tens digit= ",tens)
print("Units_digit = ",units_digit)