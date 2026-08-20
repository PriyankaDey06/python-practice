student_marks = int(input("Enter student marks : "))

if(90 <= student_marks <= 100):
    print("Grade = A")
elif(80 <= student_marks <= 89):
    print("Grade = B")
elif(70 <= student_marks <= 79):
    print("Grade = C")
elif(60 <= student_marks <= 69):
    print("Grade = D")
else:
    print("Grade = F")