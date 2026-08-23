from Crypto.Hash import SHA256
from Crypto.Signature import pkcs1_15
from Crypto.Cipher import AES,PKCS1_OAEP
from Crypto.PublicKey import RSA
import zlib
import base64


def pgp_system(message,sender_key,receiver_key):
    message_byte = message.encode("utf-8")
    h = SHA256.new(message_byte)

    sig = pkcs1_15.new(sender_key).sign(h)
    combine = message_byte + b"||"+sig
    compressed = zlib.compress(combine)

    aes_key = AES.get_random_bytes(16)
    cipher_aes = AES.new(aes_key,AES.MODE_GCM)
    cipher_text,tag = cipher_aes.encrypt_and_digest(compressed)

    cipher_rsa = PKCS1_OAEP.new(receiver_key.publickey())
    enc_aes_key = cipher_rsa.encrypt(aes_key)

    payload = base64.b64encode(enc_aes_key+cipher_aes.nonce+tag+cipher_text).decode("utf-8")

    with open("network.txt","w",encoding="utf-8") as f:
        f.write(payload)

    with open("network.txt","r",encoding="utf-8") as f:
        data = base64.b64decode(f.read())
    
    rec_enc_aes_key,data = data[:256],data[256:]
    rec_nonce,rec_tag,rec_cipher_text = data[:16],data[16:32],data[32:]

    dec_aes_key = PKCS1_OAEP.new(receiver_key).decrypt(rec_enc_aes_key)

    decrypted_compressed = AES.new(dec_aes_key,AES.MODE_GCM,nonce=rec_nonce).decrypt_and_verify(rec_cipher_text,tag)

    decompressed = zlib.decompress(decrypted_compressed)
    rec_msg, rec_sig = decompressed.rsplit(b"||",1)

    try:
        pkcs1_15.new(sender_key.publickey()).verify(
            SHA256.new(rec_msg),rec_sig
        )
        status = "SUCCESS"
    except:
        status ="FAILED"

    print(rec_msg.decode("utf-8"))

sender_key = RSA.generate(2048)
receiver_key = RSA.generate(2048)

text = "I Love Manjura"
pgp_system(text,sender_key,receiver_key)


