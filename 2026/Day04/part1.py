with open("input.txt", "r", encoding="utf-8") as f:
    res = 0
    for line in f:
        line = line.strip()

        s = line
        n = len(s)

        for k in range(1, n + 1):
            bad = False
            letters = ["."] * k
            for i in range(n):
                c = s[i]
                if c == "?":
                    continue
                
                idx = i % k
                if letters[idx] != "." and letters[idx] != c:
                    bad = True
                    break
                letters[idx] = c
            if not bad:
                res += k
                break

    print(res)

