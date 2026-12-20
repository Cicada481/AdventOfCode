with open("input.txt", "r", encoding="utf-8") as f:
    seen = set()

    for line in f:
        line = line.strip()
        buttons = [b[1:-1] for b in line.split()]

    def apply_button(num, button):
        s = str(num)

        if len(button) == 1:
            if num == 0:
                return int(button)
            return int(s + button)
        elif button[0] == "*":
            return num * int(button[1:])
        elif button[0] == "/":
            return num // int(button[1:])
        elif len(button) >= 4 and button[1:3] == "->":
            res = ""
            digit1 = button[0]
            digit2 = button[3]
            for c in s:
                if c == digit1:
                    res += digit2
                else:
                    res += c
            return int(res)
        elif button == "oct":
            return int(oct(num)[2:])
        elif button == "bksp":
            if len(s) == 1:
                return 0
            return int(s[:-1])
        else:
            print(f"Could not parse button: {button}")
            return 0

    stack = [0]
    while stack:
        num = stack.pop()
        if num in seen:
            continue
        seen.add(num)
        for button in buttons:
            new_num = apply_button(num, button)
            if len(str(new_num)) <= 4:
                stack.append(new_num)
    
    print(sum(seen))
        