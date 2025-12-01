import string

def playfair_key_matrix(key):
    key = "".join(dict.fromkeys(key.replace("j", "i") + string.ascii_lowercase.replace("j", "")))
    m = [list(key[i:i+5]) for i in range(0,25,5)]
    return m

def find_pos(m, c):
    for i in range(5):
        for j in range(5):
            if m[i][j] == c:
                return i, j

def playfair_encrypt(msg, key):
    msg = msg.replace("j","i").replace(" ","")
    if len(msg)%2: msg += "x"
    m = playfair_key_matrix(key)
    res = ""
    for a,b in zip(msg[0::2], msg[1::2]):
        r1,c1 = find_pos(m,a)
        r2,c2 = find_pos(m,b)
        if r1 == r2:
            res += m[r1][(c1+1)%5] + m[r2][(c2+1)%5]
        elif c1 == c2:
            res += m[(r1+1)%5][c1] + m[(r2+1)%5][c2]
        else:
            res += m[r1][c2] + m[r2][c1]
    return res

key = "playfair"
pt  = "hello"
ct  = playfair_encrypt(pt, key)
print("CT:", ct)
