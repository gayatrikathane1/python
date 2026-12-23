print("Student Marks Calculator")

english = float(input("Enter English marks: "))
maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
hindi = float(input("Enter Hindi marks: "))
computer = float(input("Enter Computer marks: "))

total = english + maths + science + hindi + computer

percentage = (total / 500) * 100

print("Total Marks:", total)
print("Percentage:", percentage, "%")

if percentage >= 90:
    print("Grade: A")

elif percentage >= 80:
    print("Grade: B")

elif percentage >= 70:
    print("Grade: C")

elif percentage >= 40:
    print("Grade: D")

else:
    print("Fail")