def rail_encrypt(text, rails):
    fence = [[] for _ in range(rails)]
    row, step = 0, 1
    for char in text:
        fence[row].append(char)
        if row == 0: step = 1
        elif row == rails-1: step = -1
        row += step
    return ''.join(sum(fence, []))

def rail_decrypt(cipher, rails):
    pattern = []
    row, step = 0, 1
    for _ in cipher:
        pattern.append(row)
        if row == 0: step = 1
        elif row == rails-1: step = -1
        row += step
    res = [''] * len(cipher)
    idx = 0
    for r in range(rails):
        for i, p in enumerate(pattern):
            if p == r:
                res[i] = cipher[idx]
                idx += 1
    return ''.join(res)

pt = "HELLO WORLD"
ct = rail_encrypt(pt, 3)
print("CT:", ct)
print("PT:", rail_decrypt(ct, 3))
