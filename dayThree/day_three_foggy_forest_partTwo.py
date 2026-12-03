import sys

# disgusting solution, but it works *shrugs*
# usage: python day_three_foggy_forest.py [fileName]

def read_file(fileName: str) -> list[str]:
    listOfLines: list[str] = []
    with open(fileName) as file:
        for line in file:
            listOfLines.append(line)
    return listOfLines

def countTrees(treeMap: list[str]) -> int:
    squareCount: int = 0
    for i in range(0, len(treeMap)):
        for j in range(0, len(treeMap[0])):
            if treeMap[i][j] == '#':
                for offset in range(1, len(treeMap)):
                    for rotation in range(0, offset): 
                        if((0 <= j - rotation < j + offset - rotation < len(treeMap)) and (0 <= i < i + offset < len(treeMap)) and treeMap[i + offset - rotation][j - rotation] == treeMap[i + rotation][j+offset-rotation] == treeMap[i+offset][j+offset-2*rotation] == '#'):
                            squareCount+=1
    return squareCount

                
if __name__ == "__main__":
    fileName: str = sys.argv[1]
    treeMap: list[str] = read_file(fileName)
    print(countTrees(treeMap))
