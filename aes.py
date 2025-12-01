from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad
key=b"sathwjjufuffikkk"
iv=b"sathwkkkkkkkkikk"
D=AES.new(key,AES.MODE_CBC,iv)
pt=b"secret message"
ct=D.encrypt(pad(pt,AES.block_size))
dec=AES.new(key,AES.MODE_CBC,iv).decrypt(ct)
print(ct.hex())
print(unpad(dec,AES.block_size))
#pip install pycryptodome