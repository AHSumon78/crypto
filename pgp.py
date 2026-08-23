import hashlib
import random

SUCCESS = "SUCCESS"
FAILED = "FAILED"


def get_hash(message):
    return int(hashlib.sha256(message.encode()).hexdigest(), 16) % 1000


def rsa_process(data, key, n):
    return pow(data, key, n)


def sym_cipher(text, key):
    return "".join(chr(ord(c) ^ key) for c in text)


def pgp_system(
    message, sender_priv, sender_pub, receiver_priv, receiver_pub, n
):
    session_key = random.randint(1, 100)

    # ==========================================
    # SENDER SIDE
    # ==========================================
    print("=== SENDER SIDE ===")

    # Step 1: H (Hash Generation)
    msg_hash = get_hash(message)

    # Step 2: DP (Digital Signature using Sender's Private Key)
    signature = rsa_process(msg_hash, sender_priv, n)

    # Step 3: Concatenation (M + S)
    # মেসেজ এবং সিগনেচারকে একসাথে প্যাক করা হচ্ছে
    combined_data = f"{message}||{signature}"

    # Step 4: EC (Symmetric Encryption of M+S using Session Key -> C')
    encrypted_combined_data = sym_cipher(combined_data, session_key)

    # Step 5: EP (Asymmetric Encryption of Session Key using Receiver's Public Key -> C'')
    encrypted_session_key = rsa_process(session_key, receiver_pub, n)

    print(f"Generated Session Key (Ks): {session_key}")
    print(f"Digital Signature (S): {signature}")
    print(f"Encrypted Payload (C'): {repr(encrypted_combined_data)}")
    print(f"Encrypted Session Key (C''): {encrypted_session_key}\n")

    # Step 6: Transmission through Network (output.txt)
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(encrypted_combined_data + "\n")
        f.write(str(encrypted_session_key) + "\n")

    # ==========================================
    # RECEIVER SIDE
    # ==========================================
    print("=== RECEIVER SIDE ===")

    # Network File Read
    with open("output.txt", "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
        encrypted_combined_data_f = lines[0]
        encrypted_session_key_f = int(lines[1])

    # Step 1: DP (Decrypt Session Key using Receiver's Private Key)
    decrypted_session_key = rsa_process(
        encrypted_session_key_f, receiver_priv, n
    )

    # Step 2: DC (Decrypt Payload using Decrypted Session Key)
    decrypted_combined_data = sym_cipher(
        encrypted_combined_data_f, decrypted_session_key
    )

    # Step 3: Separate Message (M) and Signature (S)
    decrypted_msg, decrypted_sig_str = decrypted_combined_data.split("||")
    decrypted_signature = int(decrypted_sig_str)

    # Step 4: Verification (Hash M and Decrypt S using Sender's Public Key)
    decrypted_msg_hash = get_hash(decrypted_msg)
    recovered_hash = rsa_process(decrypted_signature, sender_pub, n)

    auth_status = (
        SUCCESS if decrypted_msg_hash == recovered_hash else FAILED
    )

    print(f"Decrypted Session Key: {decrypted_session_key}")
    print(f"Decrypted Message: {decrypted_msg}")
    print(f"Extracted Signature: {decrypted_signature}")
    print(f"Authentication Status: {auth_status}")


# Keys
n = 3233
sender_priv, sender_pub = 2753, 17
receiver_priv, receiver_pub = 1783, 7

pgp_system(
    "Salman Sajid", sender_priv, sender_pub, receiver_priv, receiver_pub, n
)