import hashlib
import itertools
import string
import time
from concurrent.futures import ThreadPoolExecutor

# ================= HASH FUNCTION =================
def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

# ================= PASSWORD STRENGTH =================
def password_strength(p):
    score = 0
    score += any(c.islower() for c in p)
    score += any(c.isupper() for c in p)
    score += any(c.isdigit() for c in p)
    score += any(c in string.punctuation for c in p)

    if len(p) < 6 or score <= 1:
        return "WEAK ❌"
    elif len(p) >= 8 and score >= 3:
        return "STRONG ✅"
    else:
        return "MEDIUM ⚠️"12

# ================= TARGET PASSWORD =================
password = input("Enter password to test: ")
print("Strength:", password_strength(password))

target_hash = sha256_hash(password)

# ================= DICTIONARY ATTACK =================
dictionary = [
    "password", "admin", "welcome", "hello", "test",
    "user", "root", "india", "123456"
]

def dictionary_attack():
    for word in dictionary:
        if sha256_hash(word) == target_hash:
            return word
    return None

# ================= HYBRID ATTACK =================
def hybrid_attack():
    for word in dictionary:
        for num in range(1000):
            guess = f"{word}{num}"
            if sha256_hash(guess) == target_hash:
                return guess
    return None

# ================= MULTITHREADED BRUTE FORCE =================
chars = string.ascii_lowercase + string.digits

def brute_force_worker(prefix, length):
    for suffix in itertools.product(chars, repeat=length):
        guess = prefix + ''.join(suffix)
        if sha256_hash(guess) == target_hash:
            return guess
    return None

def multithread_bruteforce(max_len=5, threads=4):
    for length in range(1, max_len + 1):
        with ThreadPoolExecutor(max_workers=threads) as executor:
            futures = []
            for c in chars:
                futures.append(
                    executor.submit(brute_force_worker, c, length - 1)
                )

            for future in futures:
                result = future.result()
                if result:
                    return result
    return None

# ================= EXECUTION =================
start = time.time()

print("\n🔍 Running dictionary attack...")
found = dictionary_attack()

if not found:
    print("🔍 Running hybrid attack...")
    found = hybrid_attack()

if not found:
    print("⚡ Running multithreaded brute force...")
    found = multithread_bruteforce()

end = time.time()

# ================= RESULT =================
if found:
    print("\n✔ PASSWORD CRACKED")
    print("Password :", found)
else:
    print("\n❌ Password not cracked")

print(f"Time taken: {end - start:.2f} seconds")