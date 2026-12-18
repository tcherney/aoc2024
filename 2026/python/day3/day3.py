### Thoughts, scan through left to right, if we see a tree we then check the corresponding corners to see if its a square
### do this line by line, only have to check trees to the right since that tree would already have been checked by what came before

def day3_part1(file_input):
    with open(file_input) as f:
        board = f.readlines()
    ans = 0
    n = len(board)
    m = len(board[0])
    for i in range(n):
        for j in range(m):
            if board[i][j] == '#':
                #scan
                side = 0
                for k in range(j+1, m):
                    side += 1
                    if board[i][k] == '#':
                        if i+side < n and j+side < m and board[i+side][k] == '#' and board[i][j+side] == '#':
                            ans += 1
    return ans

if __name__ == "__main__":
    #TODO current answer 517 too high but works on test input, add more tests see if a case fails
    print(day3_part1("./day3/input.txt"))