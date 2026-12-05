import sys
from itertools import product

def read_from_file(fileName: str) -> list[str]:
    with open(fileName) as file:
        return [instruction.strip('[]\n') for instruction in file.readline().split(" ")]

def calculateEachUniqueNumber(buttons: list[str]) -> int:
    uniqueNumbers: set[int] = set()
    for ins1, ins2, ins3 in product(buttons, buttons, buttons):
        uniqueNumbers.add(resolveInstruction(resolveInstruction(resolveInstruction(0, ins1), ins2), ins3))
    print(uniqueNumbers)
    return sum(uniqueNumbers)

def resolveInstruction(currNumber: int, instruction: str) -> int:
    if instruction == 'bksp':
        return currNumber // 10
    elif instruction == 'oct':
        return int(oct(currNumber)[2:])
    elif instruction[1:3] == '->':
        return int(str(currNumber).replace(instruction[0], instruction[3]))
    elif instruction[0] == '*':
        return currNumber * int(instruction[1:]) 
    elif instruction[0] == '/':
        return currNumber // int(instruction[1:])
    else:
        return currNumber * 10 + int(instruction)

if __name__ == "__main__":
    fileName: str = sys.argv[1]
    instructions: list[str] = read_from_file(fileName)
    print(calculateEachUniqueNumber(instructions))
    

