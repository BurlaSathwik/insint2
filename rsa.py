import rsa
pub,pri=rsa.newkeys(1024)
msg=b'hello'
ct=rsa.encrypt(msg,pub)
pt=rsa.decrypt(ct,pri)
print(ct.hex()[:20])
print(pt)