with open("input.txt", "r", encoding="utf-8") as f:
    color_to_index = dict()
    s = "roygbv"
    for i in range(len(s)):
        color_to_index[s[i]] = i

    res = 0
    prev_index = 0
    for line in f:
        line = line.strip()

        for c in line:
            cur_index = color_to_index[c]
            res += (cur_index - prev_index - 1) % 6 + 1
            prev_index = cur_index

    print(res)


