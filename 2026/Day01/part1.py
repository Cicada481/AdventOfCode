with open("input.txt", "r", encoding="utf-8") as f:
    freq = dict()

    for line in f:
        line = line.strip()

        num = int(line)
        freq[num] = freq.get(num, 0) + 1

    list_freq = [(v, k) for k, v in freq.items()]
    list_freq.sort(reverse=True)

    res = 1
    for i in range(3):
        res *= list_freq[i][1]

    print(res)