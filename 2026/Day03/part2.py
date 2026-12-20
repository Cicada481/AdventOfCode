with open("input.txt", "r") as f:
    grid = []
    
    for line in f:
        line = line.strip()

        grid.append(list(line))

    n = len(grid)
    m = len(grid[0])

    def in_bounds(x, y):
        return 0 <= x < n and 0 <= y < m

    trees = []
    for i in range(n):
        for j in range(m):
            if grid[i][j] == "#":
                trees.append((i, j))

    res = 0
    k = len(trees)
    for index1 in range(k):
        for index2 in range(index1 + 1, k):
            i, j = trees[index1]
            nexti, nextj = trees[index2]
            if nextj <= j:
                continue
            
            di = nexti - i
            dj = nextj - j

            coords = [
                (i, j),
                (i + di, j + dj),
                (i + di + dj, j + dj - di),
                (i + dj, j - di)
            ]

            if not all(in_bounds(x, y) for x, y in coords):
                continue

            if all([grid[x][y] == "#" for x, y in coords]):
                res += 1

    print(res)