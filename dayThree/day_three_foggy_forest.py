import sys

# it's another day for SURVEY CORPS~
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
            currentOffset: int = 1
            if treeMap[i][j] == '#':
                while i + currentOffset < len(treeMap) and j + currentOffset < len(treeMap[0]):
                    if(treeMap[i+currentOffset][j] == '#' and treeMap[i][j+currentOffset] == '#' and treeMap[i+currentOffset][j+currentOffset] == '#'):
                        squareCount+=1
                    currentOffset+=1
    return squareCount

                
if __name__ == "__main__":
    fileName: str = sys.argv[1]
    treeMap: list[str] = read_file(fileName)
    print(countTrees(treeMap))
