# From files to an array

student_list = []

with open("students.txt", "r") as file:
    for line in file:
        student_list.append(line.strip()) # strip() Removes invisible clutter.When we read a line from a file, it usually includes a hidden newline character (\n) at the end. strip() removes whitespace and newlines from the start and end of a string.

print(student_list)

# From an array to a file

new_student = ["Anmol", "Namomi"]

with open("students.txt", "a") as file:
    for i in range(len(new_student)):
        file.write(new_student[i] + "\n") # Adding "\n" ensures each name is on a new line