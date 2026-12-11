def processDay2(filename : str) -> int:
    input = open(filename, "r")
    x: int = 0
    y: int = 0
    for line in input:
        (direction, amount) = line.split()
        if(direction.startswith('f')):
            x = x + int(amount)
        if(direction.startswith('d')):
            y = y + int(amount)
        if(direction.startswith('u')):
            y = y - int(amount)
    return x * y

if __name__ == "__main__":
    print(processDay2("Day2_input.txt"))