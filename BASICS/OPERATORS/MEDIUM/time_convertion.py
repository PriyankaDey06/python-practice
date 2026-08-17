seconds = int(input("Enter total seconds : "))

hours = seconds // 3600  
remaining = seconds % 3600
minutes = remaining // 60
sec = remaining % 60

print("Hours = ",hours)
print("Minutes = ",minutes)
print("Seconds = ",sec)