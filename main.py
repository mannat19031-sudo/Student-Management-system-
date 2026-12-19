print("STUDENT DATA")
name = "Anu"
student_class = '6th'
rollno = 4
print(name)
print(student_class)
print(rollno)
print("STUDENT RESULT")
English_marks = int(input("Enter your marks:"))
print(" English marks",English_marks)
Hindi_marks = int(input("Enter your marks :"))
print("Hindi marks",Hindi_marks)
Math_marks = int(input("Enter your marks:"))
print("Math marks",Math_marks)
Total = English_marks + Hindi_marks + Math_marks
print("Total marks",Total)
percentage = Total*100/300
print(percentage)
Average = Total/3
print("Average",Average)
if percentage >=90:
	print("result : pass")
	print("Grade: A")
	print("topper")
elif percentage >=80:
  print("Grade: B")
elif percentage >=60:
   print("Grade: C")
elif percentage >=50:
   print("Grade: D")
elif percentage <=33:
	print("Grade:E")
	print("result : fail")
