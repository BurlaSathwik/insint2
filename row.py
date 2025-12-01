def row_encrypt(text, key):
    rows = len(key)
    text += 'X' * ((rows - len(text) % rows) % rows)
    chunks = [text[i:i+rows] for i in range(0, len(text), rows)]
    order = [int(k)-1 for k in key]
    return ''.join(''.join(chunk[i] for i in order) for chunk in chunks)
def row_decrypt(cipher, key):
    rows = len(key)
    order = [int(k)-1 for k in key]              # permutation used in encryption
    inv_order = [0]*rows                         # inverse permutation
    for i, pos in enumerate(order):
        inv_order[pos] = i                       # reverse mapping

    chunks = [cipher[i:i+rows] for i in range(0, len(cipher), rows)]
    plaintext = ''.join(''.join(chunk[inv_order[i]] for i in range(rows)) 
                        for chunk in chunks)
    return plaintext.replace('X', '')            # remove padding
pt = "HELLO"
key = "3124"

ct = row_encrypt(pt, key)
print("CT:", ct)

pt2 = row_decrypt(ct, key)
print("PT:", pt2)
