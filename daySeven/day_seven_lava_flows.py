import sys

def read_data_from_file(fileName: str) -> list[str]:
    listOfLines: list[str] = []
    with open(fileName) as file:
        for line in file:
            listOfLines.append(line.rstrip())
    return listOfLines

def create_position_operation_map(listOfInstructions: list[str]) -> dict[str, list[str]]:
    mappedOperations: dict[str, list[str]] = {}
    for operation in listOfInstructions:
        [spot, instruction] = operation.split(maxsplit=1)
        if spot not in mappedOperations.keys():
            mappedOperations[spot] = []
        mappedOperations[spot].append(instruction)
    return mappedOperations

def interpret_operation(operationMap: dict[str, list[str]], operation: str) -> list[int]:
    if operation.startswith('is at'):
        return [int(x) for x in operation.split()[2].split(',')] 
    elif operation.startswith('is between'):
        splitOperation = operation.split()
        position1: list[int] = interpret_operation(operationMap, operationMap[splitOperation[2]][0])
        position2: list[int] = interpret_operation(operationMap, operationMap[splitOperation[4]][0])
        return [(position1[0] + position2[0])//2, (position1[1] + position2[1])//2]
    else:
        splitOperation = operation.split()
        position: list[int] = interpret_operation(operationMap, operationMap[splitOperation[3]][0])
        [moveX, moveY] = [int(coord) for coord in splitOperation[1].split(',')]
        return [position[0] + moveX, position[1] + moveY]

if __name__ == "__main__":
    fileName: str = sys.argv[1]
    listOfUnfilteredInstructions: list[str] = read_data_from_file(fileName) 
    mappedOperations = create_position_operation_map(listOfUnfilteredInstructions)
    print(interpret_operation(mappedOperations, mappedOperations['X'][0]))
