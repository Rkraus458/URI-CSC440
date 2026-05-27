# ASS1
# Get file name
file_name = input("Enter the file name: ")

# Read file contents
with open(file_name, 'r') as file:
    lines = file.readlines()

# Strip whitespace characters like `\n` at the end of each line
lines = [line.strip() for line in lines]

# Initialize an empty dictionary to store student data and Resident data
student_dict = {}
residents_dict = {}

n = int(lines[0])  # First line contains the number of preferences for each student
index = 1  # Start reading from the second line

# Read student data (name and preferences on the same line)
while index < (len(lines)+1)//2:
    parts = lines[index].split()
    student_name = parts[0]
    preferences = parts[1:n+1]
    student_dict[student_name] = preferences
    index += 1

# Read resident data (name and preferences on the same line)
while index < len(lines):
    parts = lines[index].split()
    resident_name = parts[0]
    preferences = parts[1:n+1]
    residents_dict[resident_name] = preferences
    index += 1

# Print the dictionaries to verify
print("Student Preferences:")
for student, prefs in student_dict.items():
    print(f"{student}: {prefs}")        

print("\nResident Preferences:")
for resident, prefs in residents_dict.items():
    print(f"{resident}: {prefs}")

matches = {}
for student, student_prefs in student_dict.items():
    for resident in student_prefs:
        resident_prefs = residents_dict.get(resident, [])
        if student in resident_prefs:
            matches[student] = resident
            break

# Print the matches
print("\nMatches:")
for student, resident in matches.items():
    print(f"{student} {resident}")