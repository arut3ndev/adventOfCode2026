import sys

# Script usage:
#python day_two_fulminating_farmland.py [path]

def get_path_length(path: str) -> int:
    currentPosition: int = 0
    wholePathLength: int = 0
    robotRotation: str = 'roygbv'
    for waypoint in path:
        currentPosition = (currentPosition + 1) % len(robotRotation)
        wholePathLength+=1
        while robotRotation[currentPosition] != waypoint:
            currentPosition = (currentPosition + 1) % len(robotRotation)
            wholePathLength+=1
    return wholePathLength

if __name__ == '__main__':
    path = str(sys.argv[1])
    print(get_path_length(path))
