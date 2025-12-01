from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
key=b'sathwikk'  # 8 bytes
iv=b'8byteivv'   # 8 bytes
cipher = DES.new(key, DES.MODE_CBC, iv)
pt=b"secret message"
ct = cipher.encrypt(pad(pt,8))
dec = DES.new(key, DES.MODE_CBC, iv).decrypt(ct)
print("CT:", ct.hex())
print("PT:", unpad(dec,8))