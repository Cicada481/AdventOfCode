import math

with open("input.txt", "r", encoding="utf-8") as f:
    adj = dict()
    
    for line in f:
        line = line.strip()
        id1, csv = line.split("-")
        id2s = csv.split(",")

        for id in id2s + [id1]:
            if id not in adj:
                adj[id] = []

        for id2 in id2s:
            adj[id1].append(id2)
            adj[id2].append(id1)

    deg2_nodes = []
    border_nodes_set = set()
    for id, ids in adj.items():
        if len(ids) == 2:
            deg2_nodes.append(id)
        if len(ids) <= 3:
            border_nodes_set.add(id)

    n = math.isqrt(len(adj))
    grid = [[0] * n for _ in range(n)]

    root = deg2_nodes[0]
    start1, start2 = adj[root]

    seen = {root, start1, start2}
    grid[0][0] = root
    grid[0][1] = start1
    grid[1][0] = start2

    for i in range(2, n):
        for cand in adj[start1]:
            if cand in border_nodes_set and cand not in seen:
                start1 = cand
                grid[0][i] = start1
                seen.add(start1)
                break

        for cand in adj[start2]:
            if cand in border_nodes_set and cand not in seen:
                start2 = cand
                grid[i][0] = start2
                seen.add(start2)
                break

    for i in range(1, n):
        for j in range(1, n):
            c1 = grid[i - 1][j]
            c2 = grid[i][j - 1]
            for x1 in adj[c1]:
                for x2 in adj[c2]:
                    if x1 == x2 and x1 not in seen:
                        grid[i][j] = x1
                        seen.add(x1)
                        break

    print(grid[n // 2][n // 2])