import base64
import zlib
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15


def pgp_system(message, sender_key, receiver_key):
    # ==================== SENDER SIDE ====================
    # 1. Hash & Sign
    msg_bytes = message.encode("utf-8")
    h = SHA256.new(msg_bytes)
    signature = pkcs1_15.new(sender_key).sign(h)

    # 2. Combine & Compress
    combined = msg_bytes + b"||" + signature
    compressed = zlib.compress(combined)

    # 3. AES Encrypt Data (Symmetric)
    aes_key = AES.get_random_bytes(16)  # 128-bit Session Key
    cipher_aes = AES.new(aes_key, AES.MODE_GCM)
    ciphertext, tag = cipher_aes.encrypt_and_digest(compressed)

    # 4. RSA Encrypt AES Key (Asymmetric)
    cipher_rsa = PKCS1_OAEP.new(receiver_key.publickey())
    enc_aes_key = cipher_rsa.encrypt(aes_key)

    # Package payload (Payload format: enc_key || nonce || tag || ciphertext)
    payload = base64.b64encode(
        enc_aes_key + cipher_aes.nonce + tag + ciphertext
    ).decode("utf-8")

    # Send over network file
    with open("network.txt", "w") as f:
        f.write(payload)

    # ==================== RECEIVER SIDE ====================
    with open("network.txt", "r") as f:
        data = base64.b64decode(f.read())

    # Extract components
    rec_enc_key, data = data[:256], data[256:]  # RSA-2048 key length = 256 bytes
    nonce, tag, ciphertext = data[:16], data[16:32], data[32:]

    # 1. Decrypt Session Key using RSA
    dec_aes_key = PKCS1_OAEP.new(receiver_key).decrypt(rec_enc_key)

    # 2. Decrypt Compressed Data using AES
    cipher_aes = AES.new(dec_aes_key, AES.MODE_GCM, nonce=nonce)
    dec_compressed = cipher_aes.decrypt_and_verify(ciphertext, tag)

    # 3. Decompress & Separate
    dec_combined = zlib.decompress(dec_compressed)
    rec_msg, rec_sig = dec_combined.rsplit(b"||", 1)

    # 4. Verify Signature
    try:
        pkcs1_15.new(sender_key.publickey()).verify(
            SHA256.new(rec_msg), rec_sig
        )
        status = "SUCCESS"
    except (ValueError, TypeError):
        status = "FAILED"

    print(f"Decrypted Message: {rec_msg.decode('utf-8')}")
    print(f"Status           : {status}")


# --- Key Generation & Execution ---
sender_key = RSA.generate(2048)
receiver_key = RSA.generate(2048)
text = input("Enter message: ")
pgp_system(text, sender_key, receiver_key)