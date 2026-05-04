import hashlib

# ---------------- RSA KEY GENERATION ----------------
p = 13
q = 17

n = p * q
phi = (p - 1) * (q - 1)

e = 5  # public key

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

# ---------------- HASH FUNCTION ----------------
def hash_message(message):
    return int(hashlib.sha256(message.encode()).hexdigest(), 16)

# ---------------- SIGN MESSAGE ----------------
def sign(message, d, n):
    hashed = hash_message(message)
    signature = pow(hashed, d, n)
    return signature

# ---------------- VERIFY SIGNATURE ----------------
def verify(message, signature, e, n):
    hashed = hash_message(message)
    decrypted_hash = pow(signature, e, n)

    if hashed % n == decrypted_hash:
        return True
    else:
        return False

# ---------------- TEST ----------------
message = "Hello"

signature = sign(message, d, n)

print("Message:", message)
print("Signature:", signature)

# Verification (correct message)
result = verify(message, signature, e, n)
print("Verification (original):", result)

# Modify message
fake_message = "Hella"

result2 = verify(fake_message, signature, e, n)
print("Verification (tampered):", result2)