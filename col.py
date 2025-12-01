def col_enc(pt,key):
    n=len(key)
    cols=[pt[i::n] for i in range(n)]
    order=sorted(range(n), key=lambda i:key[i])
    return ''.join(cols[i] for i in order)

def col_dec(ct,key):
    n=len(key); L=len(ct)
    lens=[(L//n)+(1 if i<(L%n) else 0) for i in range(n)]
    order=sorted(range(n), key=lambda i:key[i])
    cols={order[i]:list(ct[sum(lens[:i]):sum(lens[:i+1])]) for i in range(n)}
    out=""
    for i in range(max(lens)):
        for c in range(n):
            if cols[c]:
                out+=cols[c].pop(0)
    return out

print(col_enc("defendtheeastwall", "4312567"))
print(col_dec(col_enc("defendtheeastwall","4312567"),"4312567"))
