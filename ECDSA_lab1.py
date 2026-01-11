import random
import hashlib

# secp256k1
# y^2 = x^3 + ax + b (mod p)
# y^2 = x^3 + 7 (mod 2^256−2^32−977) <- now

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F # constant - 2^256−2^32−977
a = 0 # constant
b = 7 # constant
G = (
    55066263022277343669578718895168534326250603453777594175500187360389116729240,
    32670510020758816978083085130507043184471273380659243275938904335757337482424
)     # constant
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

def modinv(a, p):
    if a == 0:
        raise ZeroDivisionError("division by zero")
    lm, hm = 1, 0
    low, high = a % p, p
    while low > 1:
        r = high // low
        nm = hm - lm * r
        new = high - low * r
        hm, lm = lm, nm
        high, low = low, new
    return lm % p

def ec_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        m = (3 * x1 * x1 + a) * modinv(2 * y1, p) % p
    else:
        m = ((y2 - y1) * modinv(x2 - x1, p)) % p
    x3 = (m * m - x1 - x2) % p
    y3 = (m * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, P):
    R = None
    Q = P
    while k > 0:
        if k & 1:
            R = ec_add(R, Q)
        Q = ec_add(Q, Q)
        k >>= 1
    return R

def generate_keypair():
    private_key = random.randint(1, n - 1)
    public_key = ec_mul(private_key, G)
    return private_key, public_key

def hash_message(message):
    h = hashlib.sha256()
    h.update(message.encode())
    return int(h.hexdigest(), 16)


def sign(message, private_key):
    e = hash_message(message)
    while True:
        k = random.randint(1, n - 1)
        x, y = ec_mul(k, G)
        r = x % n
        if r == 0:
            continue
        k_inv = modinv(k, n)
        s = (k_inv * (e + r * private_key)) % n
        if s == 0:
            continue
        return (r, s)

def verify(message, signature, public_key):
    r, s = signature
    if not (1 <= r < n and 1 <= s < n):
        return False
    e = hash_message(message)
    w = modinv(s, n)
    u1 = (e * w) % n
    u2 = (r * w) % n
    X = ec_add(ec_mul(u1, G), ec_mul(u2, public_key))
    if X is None:
        return False
    x, y = X
    return (x % n) == r

if __name__ == "__main__":
    private_key, public_key = generate_keypair()
    print("Private key:", private_key)
    print("Public key:", public_key)

    message = "Hello ECDSA via secp256k1"
    signature = sign(message, private_key)
    print("\nMessage:", message)
    print("Signature (r, s):", signature)

    is_valid = verify(message, signature, public_key)
    print("\nSignature correct?", is_valid)