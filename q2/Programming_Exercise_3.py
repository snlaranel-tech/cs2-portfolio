#Problem 1: Science Club Supply Organizer
supplies = ["Glue", "Scissors", "Paper"] #list titled supplies containing the original 3 supplies
print("Original Supplies:")
print(supplies) #displays the list

supplies.append("Tape") #.append() adds a single item to the end of a list. Adding Tape to the original list with the new index 3
print("\nAfter Adding Tape:")
print(supplies)

supplies.insert(1, "Markers") #.insert() adds a single element to a list at a specific index, shifting all existing elements to the right. Adds Markers to index 1
print("\nAfter Inserting Markers:")
print(supplies)

supplies.remove("Glue") #.remove() deletes the first occurrence of a specified value from a list or a set, needing to be given te specific value not the index. Removes Glue
print("\nAfter Removing Glue:")
print(supplies)

print("\nTotal Supplies:", len(supplies)) #len() returns the number of items in an object as an integer. Displays the total number of supplies in the list



#Problem 2: Classroom Attendance Counter
attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]
for i in range(len(attendance)):
  print(f"Student {i + 1}: {attendance[i]}")

print("\nAttendance Summary")
print("Total Students:", len(attendance))
print("Present:", attendance.count("Present"))
print("Absent:", attendance.count("Absent"))
