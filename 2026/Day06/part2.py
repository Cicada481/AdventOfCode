import math

with open("input.txt", "r", encoding="utf-8") as f:
    adj = dict()
    
    for line in f:
        line = line.strip()
        id1, csv = line.split("-")
        id1 = int(id1)
        id2s = [int(i) for i in csv.split(",")]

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

    id_to_pos = dict()
    for i in range(0, n):
        for j in range(0, n):
            id = grid[i][j]
            id_to_pos[id] = (i, j)

    # true_x1, true_y1 = (11, 20)
    # true_x2, true_y2 = (10, 22)
    true_x1, true_y1 = (47, 30)
    true_x2, true_y2 = (29, 59)
    true_vector = (true_x2 - true_x1, true_y2 - true_y1)

    matrices = [
        [[1, 0], [0, 1]],
        [[1, 0], [0, -1]],
        [[-1, 0], [0, 1]],
        [[-1, 0], [0, -1]],
        [[0, 1], [1, 0]],
        [[0, 1], [-1, 0]],
        [[0, -1], [1, 0]],
        [[0, -1], [-1, 0]]
    ]

    def multiply(matrix, vector):
        b1, b2 = vector
        a1, a2 = matrix
        a11, a12 = a1
        a21, a22 = a2
        return (a11 * b1 + a12 * b2, a21 * b1 + a22 * b2)

    # T = 7
    T = 2026
    x1, y1 = id_to_pos[1]
    x2, y2 = id_to_pos[2]
    xT, yT = id_to_pos[T]
    relative_vector = (x2 - x1, y2 - y1)
    relative_vectorT = (xT - x1, yT - y1)

    for matrix in matrices:
        if multiply(matrix, relative_vector) == true_vector:
            w1, w2 = multiply(matrix, relative_vectorT)
            true_posT = (true_x1 + w1, true_y1 + w2)
            true_xT, true_yT = true_posT
            print(f"{true_xT},{true_yT}")
            break