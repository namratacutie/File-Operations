# ============================================================
# Question 2 - File Operations: Read, Split, and Store Data
# ============================================================
# This program reads data from a text file (TheData.txt),
# splits each line into a number and a colour, groups the
# numbers by colour into separate arrays, and then saves
# each colour's numbers into its own text file.
# ============================================================


# ============================================================
# PART (a) - ReadData() function
# ============================================================
# PURPOSE: Asks the user for a filename, opens that file,
#          reads every line into a 1D array, and returns it.
# HOW IT WORKS:
#   1. input() asks the user to type the filename
#   2. open(fileName, "r") opens the file in READ mode ("r")
#   3. We loop through every line in the file
#   4. .strip() removes the newline character (\n) at the end
#   5. .append() adds each cleaned line to our array
#   6. return sends the filled array back to whoever called it
# ============================================================
def ReadData():
    # Step 1: Ask the user to type the name of the file they want to read
    fileName = input("Enter the file name: ")

    # Step 2: Create an empty list (array) that will hold all lines from the file
    dataArray = []

    # Step 3: Use try/except so the program doesn't crash if the file doesn't exist
    try:
        # Step 4: Open the file in READ mode ("r")
        # "with" automatically closes the file when we're done - no need to manually close
        with open(fileName, "r") as file:

            # Step 5: Loop through each line in the file, one at a time
            # The variable "line" holds the current line's text (e.g., "10,red\n")
            for line in file:

                # Step 6: .strip() removes any extra whitespace and the \n (newline) at the end
                # e.g., "10,red\n" becomes "10,red"
                # .append() adds this cleaned string to the end of our dataArray list
                dataArray.append(line.strip())

        # Step 7: Return the filled array back to the caller
        # This sends the data OUT of the function so we can use it elsewhere
        return dataArray

    # Step 8: If the file doesn't exist, Python throws a FileNotFoundError
    # We catch it here and print a friendly message instead of crashing
    except FileNotFoundError:
        print("Error: File not found. Please check the filename and try again.")
        return []  # Return an empty list so the program doesn't crash later

# ============================================================
# PART (b) + (d) - SplitData() procedure (combined)
# ============================================================
# PURPOSE: Takes the 1D string array from ReadData(), splits
#          each string into an integer and a colour, stores
#          the integer in the matching colour's array, then
#          calls StoreData() to save each array to its file.
# HOW IT WORKS:
#   1. Create 6 empty arrays — one for each colour
#   2. Loop through every string in DataArray (e.g., "10,red")
#   3. .split(",") breaks the string at the comma into 2 parts
#      e.g., "10,red".split(",") gives ["10", "red"]
#   4. int() converts the string "10" to the integer 10
#   5. .strip().lower() cleans whitespace and makes lowercase
#      so "Red", " red", "RED" all become "red"
#   6. if/elif checks which colour it is and appends to that array
#   7. (Part d) Call StoreData() for each colour array + filename
# ============================================================
def SplitData(DataArray):
    # Step 1: Declare six empty arrays — one for each colour
    Red = []
    Green = []
    Blue = []
    Orange = []
    Yellow = []
    Pink = []

    # Step 2: Loop through every string in the DataArray
    # Each "data" is a string like "10,red"
    for data in DataArray:

        # Step 3: Split the string at the comma ","
        # "10,red".split(",") → ["10", "red"]
        # parts[0] = "10" (the number as a string)
        # parts[1] = "red" (the colour)
        parts = data.split(",")

        # Step 4: Convert the first part from string to integer
        # int("10") → 10
        number = int(parts[0])

        # Step 5: Get the colour, strip whitespace, make lowercase
        # .strip() removes leading/trailing spaces (e.g., " red " → "red")
        # .lower() makes it lowercase (e.g., "Red" → "red")
        # This ensures matching works regardless of case or extra spaces
        colour = parts[1].strip().lower()

        # Step 6: Check which colour it matches and add the number
        # to the correct array using if/elif
        if colour == "red":
            Red.append(number)       # Add the number to the Red array

        elif colour == "green":
            Green.append(number)     # Add the number to the Green array

        elif colour == "blue":
            Blue.append(number)      # Add the number to the Blue array

        elif colour == "orange":
            Orange.append(number)    # Add the number to the Orange array

        elif colour == "yellow":
            Yellow.append(number)    # Add the number to the Yellow array

        elif colour == "pink":
            Pink.append(number)      # Add the number to the Pink array

    # ============================================================
    # PART (d) - Call StoreData() for each colour
    # ============================================================
    # Now that all numbers are sorted into their colour arrays,
    # we call StoreData() six times — once for each colour.
    # Each call passes the colour's array and the matching filename.
    StoreData(Red, "Red.txt")
    StoreData(Green, "Green.txt")
    StoreData(Blue, "Blue.txt")
    StoreData(Orange, "Orange.txt")
    StoreData(Yellow, "Yellow.txt")
    StoreData(Pink, "Pink.txt")

    # Print a summary to show how many numbers went to each colour
    print(f"Red: {len(Red)} numbers stored")
    print(f"Green: {len(Green)} numbers stored")
    print(f"Blue: {len(Blue)} numbers stored")
    print(f"Orange: {len(Orange)} numbers stored")
    print(f"Yellow: {len(Yellow)} numbers stored")
    print(f"Pink: {len(Pink)} numbers stored")

# ============================================================
# PART (c) - StoreData() procedure
# ============================================================
# PURPOSE: Takes an array of data and a filename, then APPENDS
#          (adds to the end of) that data into the file.
# HOW IT WORKS:
#   1. open(fileName, "a") opens the file in APPEND mode ("a")
#      - "a" means ADD to the end (doesn't delete existing content)
#      - "w" would OVERWRITE (delete everything and start fresh)
#      - "r" is for READING only
#   2. We loop through each item in the array
#   3. str() converts the integer to a string (files can only store text)
#   4. "\n" adds a newline so each number goes on its own line
#   5. Exception handling catches any errors (e.g., disk full, permissions)
# ============================================================
def StoreData(DataToStore, fileName):
    # Use try/except for exception handling (required by part c)
    try:
        # Open the file in APPEND mode ("a") so we ADD data, not overwrite
        with open(fileName, "a") as file:

            # Loop through each item in the DataToStore array
            for item in range(len(DataToStore)):

                # Convert the integer to a string (files only store text)
                # Add "\n" (newline) so each number is on a separate line
                file.write(str(DataToStore[item]) + "\n")

    # Catch ANY error that might happen during file writing
    except Exception as e:
        # Print the error message so we know what went wrong
        print(f"Error while writing to {fileName}: {e}")


# ============================================================
# MAIN PROGRAM - This is where the program starts running
# ============================================================
# The order matters! We must:
#   1. FIRST read the data from the file (ReadData)
#   2. THEN split and store the data (SplitData)
# ============================================================

# Step 1: Call ReadData() to read the file and get the array of strings
# The returned array is stored in the variable "Data"
Data = ReadData()

# Step 2: Only proceed if Data is not empty (i.e., the file was found)
if Data:
    # Call SplitData() and pass the Data array as the parameter
    # This will split the data AND store it to the colour files (part d)
    SplitData(Data)
    print("\nData processing complete!")
else:
    print("No data to process.")
