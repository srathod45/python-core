marks = int(input("Enter Marks: "))

if marks < 0 or marks > 100:
    print("Invalid Marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Fail")
age = int(input("Enter your Age:"))
has_id = input("Has id yes/No:").strip().lower()
if age>18 and has_id=="yes":
    if marks>60:
        print("Eligible For Exam & Scholarship")
    else:
        print("Eligible For Exam Only")
else:
    print("Not Eligible")