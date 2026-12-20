with open("input.txt", "r", encoding="utf-8") as f:
    color_to_index = dict()
    s = "roygbv"
    for i in range(len(s)):
        color_to_index[s[i]] = i

    freq = dict()
    for line in f:
        line = line.strip()

        for c in line:
            freq[c] = freq.get(c, 0) + 1

    ordered_freqs = []
    for c in "oygbvr"[::-1]:
        if c in freq:
            ordered_freqs.append((color_to_index[c], freq[c]))

    prev_index = 0
    res = 0
    for cur_index, frequency in ordered_freqs:
        res += (cur_index - prev_index - 1) % 6 + 1
        res += 6 * (frequency - 1)
        prev_index = cur_index

    print(res)


