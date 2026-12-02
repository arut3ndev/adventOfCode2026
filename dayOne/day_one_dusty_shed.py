import sys
from collections import Counter
def read_file(file_name: str) -> list[int]: 
    listOfLines = []
    with open(file_name) as file:
        for line in file:
            listOfLines.append(int(line))
    return listOfLines

if __name__ == "__main__":
    file_name = sys.argv[1]
    listOfIds: list[int] = read_file(file_name)
    mostCommonIds: list[int] = [x[0] for x in Counter(listOfIds).most_common(3)]
    finalValue: int = 1
    for id in mostCommonIds:
        finalValue *= id
    print(finalValue)

