with open("input.txt", "r") as f:
    grid = []
    
    for line in f:
        line = line.strip()

        grid.append(list(line))

    n = len(grid)
    m = len(grid[0])

    res = 0
    for i in range(n):
        for j in range(m):
            for s in range(1, min(n - i, m - j)):
                coords = [(i, j), (i+s, j), (i, j+s), (i+s, j+s)]
                if all([grid[x][y] == "#" for x, y in coords]):
                    res += 1

    print(res)