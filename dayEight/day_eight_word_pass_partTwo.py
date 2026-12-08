import sys

def read_parameters_from_file(fileName: str) -> tuple[str, int ,int]:
    with open(fileName) as file:
        seed: str = file.readline().split()[1]
        passwordStart: int = int(file.readline().split()[2])
        passwordLength: int = int(file.readline().split()[2])
        return seed, passwordStart, passwordLength
def find_password(seed: str, passwordStart: int, passwordLength: int) -> str:
    currentPassword: str = seed
    currentlyCutChars: int = 0
    iterLength = 1
    while len(currentPassword) + currentlyCutChars - 1 <= passwordStart + passwordLength:
        currentPassword += currentPassword[0:iterLength][::-1]
        currentPassword = currentPassword[1:]
        currentlyCutChars += 1 
        iterLength += 1
    return currentPassword[passwordStart - currentlyCutChars - 1:passwordStart - currentlyCutChars - 1 + passwordLength]

if __name__ == '__main__':
    fileName = sys.argv[1]
    seed, passwordStart, passwordLength = read_parameters_from_file(fileName)
    passwordStart+=100000000000000
    print(find_password(seed, passwordStart, passwordLength))
