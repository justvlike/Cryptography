import asyncio
import random

pub_key = (7, 77)
priv_key = (43, 77)

# Sync
def xor_encrypt_sync(text: str, key: int) -> str:
    return "".join(chr(ord(c) ^ key) for c in text)

def xor_decrypt_sync(cipher_text: str, key: int) -> str:
    return "".join(chr(ord(c) ^ key) for c in cipher_text)

# Async
async def async_send_sym_key(pub_key):
    sym_key = random.randint(1, pub_key[1] - 1)

    e, n = pub_key
    encrypted_sym_key = pow(sym_key, e, n)

    await asyncio.sleep(0.5)  # имитация сети
    return encrypted_sym_key, sym_key

def decrypt_sym_key(encrypted_sym_key, priv_key):
    d, n = priv_key
    return pow(encrypted_sym_key, d, n)

# Send sync key via async
async def main():
    encrypted_sym_key, original_sym_key = await async_send_sym_key(pub_key)
    decrypted_key = decrypt_sym_key(encrypted_sym_key, priv_key)

    print(f"Original key:   {original_sym_key}")
    print(f"Decrypted key:  {decrypted_key}")

    message = "Hello RSA-XOR!"

    encrypted_message = xor_encrypt_sync(message, decrypted_key)
    decrypted_message = xor_decrypt_sync(encrypted_message, decrypted_key)

    print(f"\nOriginal message:  {message}")
    print(f"Encrypted message: {encrypted_message}")
    print(f"Decrypted message: {decrypted_message}")

if __name__ == "__main__":
    asyncio.run(main())
