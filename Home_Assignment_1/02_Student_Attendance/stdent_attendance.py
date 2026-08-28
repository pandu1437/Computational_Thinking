# Student Attendance System

student_name = input("Enter student name: ")

present = 0
absent = 0

# 1. Mark student as Present or Absent
status = input("Enter attendance (Present/Absent): ").lower()

# 2. Update attendance immediately
if status == "present":
    present += 1
    print("Attendance updated: Present")

elif status == "absent":
    absent += 1
    print("Attendance updated: Absent")

else:
    print("Invalid attendance status")

# 3. Calculate current attendance
total_classes = present + absent

if total_classes > 0:
    attendance_percentage = (present / total_classes) * 100

    print("\nStudent Name:", student_name)
    print("Present:", present)
    print("Absent:", absent)
    print("Current Attendance:", attendance_percentage, "%")