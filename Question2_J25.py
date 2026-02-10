def ReadData():
    fileName = input("Enter the file name : ")
    dataArray = []

    try:
        with open(fileName, "r") as file:
            for line in file:
                dataArray.append(line.strip())

        return dataArray
    
    except FileNotFoundError:
        print("Error while finding the file, enter correct file name")

def SplitData(dataArray):
    Red = []
    Green = []
    Orange = []
    Pink = []
    Yellow = []
    Blue = []

    for data in dataArray:
        parts = data.split(",")
        Id = int(parts[0])
        color = parts[1].strip().lower()

        if color == "red":
            Red.append(Id)

        elif color == "green":
            Green.append(Id)

        elif color == "orange":
            Orange.append(Id)

        elif color == "pink":
            Pink.append(Id)

        elif color == "yellow":
            Yellow.append(Id)

        elif color == "blue":
            Blue.append(Id)

StoreData(Red, "Red.txt")
StoreData(Green, "Green.txt")
StoreData(Blue, "Blue.txt")
StoreData(Orange, "Orange.txt")
StoreData(Yellow, "Yellow.txt")
StoreData(Pink, "Pink.txt")

def StoreData(DataToStore, )
