from Crypto.Util.number import getPrime, bytes_to_long, long_to_bytes
import random

flag = b"SECURINETSEPS{qu4ntum_3nt4ngl3m3nt_br34ks_RS4}"

def generate_entangled_primes(bits):
    """Generate entangled primes with shared bits"""
    p = getPrime(bits)
    # Create q by flipping some bits of p
    mask = random.getrandbits(bits) & ((1 << (bits // 2)) - 1)
    q = p ^ mask
    
    # Ensure q is prime
    while not isPrime(q):
        mask = random.getrandbits(bits) & ((1 << (bits // 2)) - 1)
        q = p ^ mask
    
    return p, q

def isPrime(n, k=10):
    """Miller-Rabin primality test"""
    if n < 2: return False
    if n == 2 or n == 3: return True
    if n % 2 == 0: return False
    
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

# Generate multiple key pairs with entanglement
m = bytes_to_long(flag)
ciphertexts = []

for i in range(3):
    p, q = generate_entangled_primes(512)
    n = p * q
    e = 65537
    c = pow(m, e, n)
    ciphertexts.append((n, e, c))
    print(f"Key {i+1}:")
    print(f"n{i+1} = {n}")
    print(f"e{i+1} = {e}")
    print(f"c{i+1} = {c}")
    print()