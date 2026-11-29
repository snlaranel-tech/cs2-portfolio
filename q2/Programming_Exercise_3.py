#Problem 1: Science Club Supply Organizer
supplies = ["Glue", "Scissors", "Paper"]
print("Original Supplies:")
print(supplies)

supplies.append("Tape")
print("\nAfter Adding Tape:")
print(supplies)

supplies.insert(1, "Markers")
print("\nAfter Inserting Markers:")
print(supplies)

supplies.remove("Glue")
print("\nAfter Removing Glue:")
print(supplies)

print("\nTotal Supplies:", len(supplies))



#Problem 2: Classroom Attendance Counter
attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]
for i in range(len(attendance)):
  print(f"Student {i + 1}: {attendance[i]}")

print("\nAttendance Summary")
print("Total Students:", len(attendance))
print("Present:", attendance.count("Present"))
print("Absent:", attendance.count("Absent"))
