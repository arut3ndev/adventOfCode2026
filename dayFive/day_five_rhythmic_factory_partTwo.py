from collections import deque
import sys

def read_from_file(fileName: str) -> list[str]:
    with open(fileName) as file:
        return [instruction.strip('[]\n') for instruction in file.readline().split(" ")]

def calculateEachUniqueNumber(buttons: list[str]) -> int:
    uniqueNumbers: set[int] = set()
    numberQueue: deque[int] = deque()
    numberQueue.append(0)
    while len(numberQueue) > 0:
        currNum: int = numberQueue.popleft()
        for instruction in buttons:
            newNumber: int = resolveInstruction(currNum, instruction)
            if len(str(newNumber)) <= 4 and newNumber not in uniqueNumbers:
                uniqueNumbers.add(newNumber)
                numberQueue.append(newNumber)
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
    print()
    

