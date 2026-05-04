# ---------------- RSA IMPLEMENTATION ----------------

# Step 1: Choose two small prime numbers
p = 17
q = 11

# Step 2: Compute n and phi(n)
n = p * q
phi = (p - 1) * (q - 1)

# Step 3: Choose public key e (must be coprime with phi)
e = 7

# Step 4: Compute private key d (mod inverse of e)
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

# ---------------- ENCRYPTION ----------------
def encrypt(message, e, n):
    cipher = []
    for char in message:
        m = ord(char)  # convert char to ASCII
        c = pow(m, e, n)
        cipher.append(c)
    return cipher

# ---------------- DECRYPTION ----------------
def decrypt(cipher, d, n):
    message = ""
    for c in cipher:
        m = pow(c, d, n)
        message += chr(m)
    return message

# ---------------- TEST ----------------
msg = "ALI"

print("Original Message:", msg)

encrypted_msg = encrypt(msg, e, n)
print("Encrypted:", encrypted_msg)

decrypted_msg = decrypt(encrypted_msg, d, n)
print("Decrypted:", decrypted_msg)