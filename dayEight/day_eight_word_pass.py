import sys

def read_parameters_from_file(fileName: str) -> tuple[str, int ,int]:
    with open(fileName) as file:
        seed: str = file.readline().split()[1]
        passwordStart: int = int(file.readline().split()[2])
        passwordLength: int = int(file.readline().split()[2])
        return seed, passwordStart, passwordLength
def find_password(seed: str, passwordStart: int, passwordLength: int) -> str:
    currentPassword: str = seed
    iterLength = 1
    while len(currentPassword) <= passwordStart + passwordLength:
        currentPassword += currentPassword[iterLength-1:iterLength-1+iterLength][::-1]
        iterLength += 1
    return currentPassword[passwordStart-1:passwordStart-1+passwordLength]

if __name__ == '__main__':
    fileName = sys.argv[1]
    seed, passwordStart, passwordLength = read_parameters_from_file(fileName)
    print(find_password(seed, passwordStart, passwordLength))
