amount = int(input("Enter your amount = "))

notes_500 = (amount // 500)
remaining1 = amount % 500

notes_200 = remaining1 // 200
remaining2 = remaining1 % 200

notes_100 = remaining2 // 100
remaining3 = remaining2 % 100

notes_50 = remaining3 // 50
remaining4 = remaining3 % 50

notes_20 = remaining4 // 20
remaining5 = remaining4 % 20

notes_10 = remaining5 // 10

print("Notes : ")
print("500 notes = " ,notes_500)
print("200 notes = " ,notes_200)
print("100 notes = ",notes_100)
print("50 notes = " , notes_50)
print("20 notes = " ,notes_20)
print("10 notes = ",notes_10)