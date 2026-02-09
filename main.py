# We can read data using .read() to read entire file and .readline() to read specific line at a time

#Reading data using open method
file = open("data.txt", "r")
data = file.read()
print(data)
print(type(data))
file.close()
print("\n")

#Reading data using with open method
with open("data.txt", "r") as file:
    data = file.read()
    print(data, "\n")

#Writing into the file

#Writing using write mode
with open("data.txt","w") as file:
    file.write(f"Hello, the data is override {"\n"}")

#Writing using append mode
with open("data.txt", "a") as file:
    file.write("Hello, I have appended the file")