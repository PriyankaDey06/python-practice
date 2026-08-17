num = 9346
thousands = num // 1000
hundreds = (num // 100)%10
tens = (num // 10)%10
units = num % 10
total = thousands+hundreds+tens+units
print(total)