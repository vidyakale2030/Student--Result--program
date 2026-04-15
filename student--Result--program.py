# a) Define the function to check pass/fail 
def check_pass_fail(marks): 
 return "Pass" if marks >= 40 else "Fail" 
# b) Accept number of students 
num_students = int(input("Enter the number of students: ")) 
# Initialize lists to store marks and results 
marks_list = [] 
results = [] 
# Accept marks for each student 
for i in range(1, num_students + 1): 
 marks = float(input(f"Enter marks for student {i}: ")) 
marks_list.append(marks) 
results.append(check_pass_fail(marks)) 
# c) Display each student’s result 
print("\nStudent Results:") 
for i in range(num_students): 
  print(f"Student {i+1}: Marks = {marks_list[i]}, Result = {results[i]}") 
# d) Count total Pass and Fail 
pass_count = results.count("Pass") 
fail_count = results.count("Fail") 
print(f"\nTotal students Passed: {pass_count}") 
print(f"Total students Failed: {fail_count}")