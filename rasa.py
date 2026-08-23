import rsa
import secrets

# ১. Symmetric Key
sym_key = secrets.randbelow(256)

# ২. Sender Keys (512, 1024 বা 2048-bit দেওয়া যায়)
(sender_pub, sender_priv) = rsa.newkeys(512)

# ৩. Receiver Keys
(receiver_pub, receiver_priv) = rsa.newkeys(512)

print("Symmetric Key:", sym_key)
print("Sender Public Key:", sender_pub)
print("Receiver Public Key:", receiver_pub)