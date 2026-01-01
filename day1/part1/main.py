def main():
    lines = readLines("day1/part1/input")
    print("day1:", calc(50, lines)[1])


def readLines(filename):
    with open(filename, 'r') as file:
        return [line.strip() for line in file.readlines()]

def calc(start: int, rots: list[str]):
    res = start
    max_val = 100
    z = 0
    for r in rots:
        direction = r[0]
        distance = int(r[1:])
        if direction == "R":
            res = (res + distance) % max_val
        elif direction == "L":
            res = (res - distance) % max_val
        if res == 0:
            z += 1
    return [res, z]

if __name__ == "__main__":
    main()