#Problem 1: Science Club Supply Organizer
supplies = ["Glue", "Scissors", "Paper"] #A list variable titled supplies containing three text strings of the original supplies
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
attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"] #A list variable named attendance containing six text strings representing each student's status.

for i in range(len(attendance)): #A for loop that repeats once for every item in the list. len() calculates the total number of items, and range generates index numbers
  print(f"Student {i + 1}: {attendance[i]}")
#Runs within the for loop until every item in the list is repeated once
#i + 1 converts the zero-based index into numbers starting from 1, adding until each item is addressed
#attendance[i] grabs the specific status stored at that position in the list
#f for f-string replaces whatever is inside curly braces {} with its proper value

print("\nAttendance Summary")
print("Total Students:", len(attendance)) #Prints "Total Students:" followed by 6 as len() calculates the numerical value of the amount of values within a list
print("Present:", attendance.count("Present")) #count("Present") scans the list and counts how many times the exact word "Present" appears and prints it
print("Absent:", attendance.count("Absent")) ##count("Absent") scans the list and counts how many times the exact word "Absent" appears and prints it

