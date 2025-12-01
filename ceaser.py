def caesar_encrypt(text, shift):
    return ''.join(chr((ord(c)-97+shift)%26 + 97) if c.isalpha() else c for c in text.lower())

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

pt = "hello"
ct = caesar_encrypt(pt, 3)
print("CT:", ct)
print("PT:", caesar_decrypt(ct, 3))
