def main():
    lines = readLines("day1/part2/input")
    print("day2:", calc(50, lines)[1])

def readLines(filename):
    with open(filename, 'r') as file:
        return [line.strip() for line in file.readlines()]

def calc(start: int, rots: list[str]):
    res = start
    nums = 100
    z = 0
    for r in rots:
        # r = 'L1'
        direction = r[0] # 'L'
        distance = int(r[1:]) # 1
        if direction == 'L':
            for i in range(distance):
                res = (res - 1) % nums
                if res == 0:
                    z += 1
        elif direction == 'R':
            for i in range(distance):
                res = (res + 1) % nums
                if res == 0:
                    z += 1
    return [res, z]

if __name__ == "__main__":
    main()