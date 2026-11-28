grade_book={"student1":{"name":"anas","grade":"31"},"student2":{"name2":"alice","grade2":"57"},"student3":{"name3":"ben","grade3":"93"},"student4":{"name4":"parker","grade4":"69"},"student5":{"name5":"ahmed","grade5":"68"}}
for i in grade_book:
   print()
user=input("what student stats do you want to see for 5 students: ")
print(grade_book[user])
if user not in grade_book:
   print("sorry but the input you gave is not in the grade book if you want to try again  you can restart the code")

   
   