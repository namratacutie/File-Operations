def ReadData():
    fileName = input("Enter the file name : ")
    result_file = []

    try:
        with open(fileName, "r") as file:

            for i in file:
                result_file.append(i)

        print(result_file)
        return result_file

    except:
        print("Error reading the file")

def SplitData(DataArray):
    Red = []
    Green = []
    Blue = []

ReadData()