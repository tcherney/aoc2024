
pattern = "roygbv"
def part1(file_name):
    with open(file_name, 'r') as f:
        instructions = f.readlines()[0].strip()
    distance = 0
    curr = 0
    for i in instructions:
        if i == pattern[curr]:
            curr = (curr + 1) % len(pattern)
            distance += 1
        while i != pattern[curr]:
            curr = (curr + 1) % len(pattern)
            distance += 1
        #print(pattern[curr], distance)
    print(distance)

def part2(file_name):
    with open(file_name, 'r') as f:
        instructions = f.readlines()[0].strip()
    distances = {
        "r": ["r", "v", "b", "g", "y", "o"],
        "o": ["o", "r", "v", "b", "g", "y"],
        "y": ["y", "o", "r", "v", "b", "g"],
        "g": ["g", "y", "o", "r", "v", "b"],
        "b": ["b", "g", "y", "o", "r", "v"],
        "v": ["v", "b", "g", "y", "o", "r"]
    }
    occ = {
        "r": instructions.count("r"),
        "o": instructions.count("o"),
        "y": instructions.count("y"),
        "g": instructions.count("g"),
        "b": instructions.count("b"),
        "v": instructions.count("v")
    }
    curr = "r"
    distance = 0
    while sum(occ.values()) > 0:
        for j in distances[curr]:
            if occ[j] > 0:
                distance += 6 - distances[curr].index(j)
                occ[j] -= 1
                curr = j
                break
    print(distance)

if __name__ == "__main__":
    part1("test.txt")
    part2("input.txt")