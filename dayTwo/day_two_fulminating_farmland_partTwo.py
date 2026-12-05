from collections import Counter
import sys

# Script usage:
#python day_two_fulminating_farmland.py [path]

def get_path_length(path: str) -> int:
    currentPosition: int = 0
    wholePathLength: int = 0
    robotRotation: str = 'roygbv'
    availableCoordinates: Counter[str] = Counter(path)
    while len(availableCoordinates) > 0:
        for distance in reversed(range(1, len(robotRotation)+1)):
            calculatedPosition: int = (currentPosition + distance) % len(robotRotation)
            if(availableCoordinates[robotRotation[calculatedPosition]] != 0):
                wholePathLength += distance
                currentPosition = calculatedPosition
                availableCoordinates[robotRotation[calculatedPosition]] -= 1
                if(availableCoordinates[robotRotation[calculatedPosition]] == 0):
                    availableCoordinates.pop(robotRotation[calculatedPosition])
                break
    return wholePathLength

if __name__ == '__main__':
    path = str(sys.argv[1])
    print(get_path_length(path))
