import sys

def read_data_from_file(fileName: str) -> list[str]:
    listOfLines: list[str] = []
    with open(fileName) as file:
        for line in file:
            listOfLines.append(line.rstrip())
    return listOfLines

def findAllPossibleRepairs(board: list[str]) -> None:
    changes: int = 1
    while changes != 0:
        changes = 0
        for x in range(0, len(board)):
            for y in range(0, len(board[0])):
                if board[x][y] in ['.']:
                    deduceLink(x, y, board)
                    if board[x][y] not in ['.', '#']:
                        changes += 1

def deduceLink(x: int, y: int, board: list[str]) -> None:
    replacement: str = '.'
    topConnectors: list[str] = ['F', '|', '7', '.']
    leftConnectors: list[str] = ['F', 'L', '-', '.']
    bottomConnectors: list[str] = ['L', '|', 'J', '.']
    rightConnectors: list[str] = ['J', '-', '7', '.']
    if (x == 0 or board[x-1][y] not in topConnectors) and (y == 0 or board[x][y-1] not in leftConnectors) or (x != len(board)-1 and board[x+1][y] in bottomConnectors[:3] and y != len(board[0])-1 and board[x][y+1] in rightConnectors[:3]):
        replacement = 'F'
    elif(x == 0 or board[x-1][y] not in topConnectors) and (y == len(board[0])-1 or board[x][y+1] not in rightConnectors) or (x != len(board)-1 and board[x+1][y] in bottomConnectors[:3] and y != 0 and board[x][y-1] in leftConnectors[:3]):
        replacement = '7'
    elif(x == len(board)-1 or board[x+1][y] not in bottomConnectors) and (y == 0 or board[x][y-1] not in leftConnectors) or (x != 0 and board[x-1][y] in topConnectors[:3] and y != len(board[0])-1 and board[x][y+1] in rightConnectors[:3]):
        replacement = 'L'
    elif(x == len(board)-1 or board[x+1][y] not in bottomConnectors) and (y == len(board[0])-1 or board[x][y+1] not in rightConnectors) or (x != 0 and board[x-1][y] in topConnectors[:3] and y != 0 and board[x][y-1] in leftConnectors[:3]):
        replacement = 'J'
    elif(0 < x < len(board)-1 and board[x-1][y] in topConnectors[:3] and board[x+1][y] in bottomConnectors[:3]) or ((y == 0 or board[x][y-1] not in leftConnectors) and (y == len(board[0])-1 or board[x][y+1] not in rightConnectors)):
        replacement = '|'
    elif(0 < y < len(board[0])-1 and board[x][y-1] in leftConnectors[:3] and board[x][y+1] in rightConnectors[:3]) or ((x == 0 or board[x-1][y] not in topConnectors) and (x == len(board)-1 or board[x+1][y] not in bottomConnectors)):
        replacement = '-'
    if replacement != '.':
        board[x] = board[x][:y] + replacement + board[x][y+1:]

def calculateTimeToPrintBoard(board: list[str]) -> int:
    printingTimes: dict[str,int] = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    timeToPrint: int = 0
    for x in range(0, len(board)):
        for y in range(0, len(board[0])):
            if board[x][y] in printingTimes.keys():
                timeToPrint += (1 + x + y * 1000) * printingTimes[board[x][y]]
    return timeToPrint


if __name__ == '__main__':
    fileName: str = sys.argv[1]
    board = read_data_from_file(fileName)
    findAllPossibleRepairs(board)
    for line in board:
        print(line)
    print(calculateTimeToPrintBoard(board))
