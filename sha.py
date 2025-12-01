import hashlib
msg="dhdhduhdd dhdifu duhudh"
m = hashlib.sha256(msg.encode())
print(m.hexdigest())
