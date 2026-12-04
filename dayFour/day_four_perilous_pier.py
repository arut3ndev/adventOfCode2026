import sys

def read_file(fileName: str) -> list[str]:
    listOfLines: list[str] = []
    with open(fileName) as file:
        for line in file:
            listOfLines.append(line.rstrip())
    return listOfLines

def calculateShortestMatchingBarcode(barcode: str) -> int:
    for i in range(1, len(barcode)):
        checkSum: int = 0
        currentPos: int = 0
        instruction = [""] * i
        for char in barcode:
                if char != '?':
                    if(instruction[currentPos] == ""):
                        instruction[currentPos] = char
                    elif instruction[currentPos] != char:
                        break
                checkSum +=1
                currentPos = (currentPos + 1) % i
        if checkSum == len(barcode):
            return i
    return len(barcode)

def calculateMinimalCostOfPrintingBarcodes(listOfBarcodes: list[str]) -> int:
    sum: int = 0
    for barcode in listOfBarcodes:
       sum += calculateShortestMatchingBarcode(barcode)
    return sum

if __name__ == "__main__":
    fileName: str = sys.argv[1]
    listOfBarcodes: list[str] = read_file(fileName)
    print(calculateMinimalCostOfPrintingBarcodes(listOfBarcodes))

