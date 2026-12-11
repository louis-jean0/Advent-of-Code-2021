import sys

def processDay2Part1(filename: str) -> int:
    input = open(filename, 'r')
    x: int = 0
    y: int = 0
    for line in input:
        (direction, amount) = line.split()
        if(direction.startswith('f')):
            x = x + int(amount)
        elif(direction.startswith('d')):
            y = y + int(amount)
        elif(direction.startswith('u')):
            y = y - int(amount)
    input.close()
    return x * y

def processDay2Part2(filename: str) -> int:
    input = open(filename, 'r')
    x: int = 0
    y: int = 0
    aim: int = 0
    for line in input:
        (direction, amount) = line.split()
        if(direction.startswith('f')):
            x = x + int(amount)
            y = y + aim * int(amount)
        elif(direction.startswith('d')):
            aim = aim + int(amount)
        elif(direction.startswith('u')):
            aim = aim - int(amount)
    input.close()
    return x * y

if __name__ == "__main__":
    if(len(sys.argv) == 1):
        print("Merci d'indiquer le nom du fichier de test")
    print(processDay2Part1(sys.argv[1]))
    print(processDay2Part2(sys.argv[1]))