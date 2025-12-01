import numpy as np

def hill_encrypt(pt, key):
    pt = pt.lower().replace(" ","")
    if len(pt)%2: pt += "x"
    nums = [ord(c)-97 for c in pt]
    nums = np.array(nums).reshape(-1,2)
    key  = np.array(key)
    res = ""
    for pair in nums:
        v = key.dot(pair) % 26
        res += chr(v[0]+97) + chr(v[1]+97)
    return res

key = [[3,3],[2,5]]   # invertible mod 26
pt  = "hi"
ct  = hill_encrypt(pt, key)
print("CT:", ct)
