from  Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP,AES
from Crypto.Signature import pkcs1_15
import zlib
import base64

def pgp_system(message,sender_key,receiver_key):
    msg_bytes = message.encode("utf-8")
    h = SHA256.new(msg_bytes)
    sig = pkcs1_15.new(sender_key).sign(h)

    combined = msg_bytes + b"||"+sig
    compressed = zlib.compress(combined)

    aes_key = AES.get_random_bytes(16)
    cipher_aes = AES.new(aes_key,AES.MODE_GCM)
    cipher_text,tag = cipher_aes.encrypt_and_digest(compressed)

    rsa_cipher = PKCS1_OAEP.new(receiver_key.public_key())
    encrypted_key = rsa_cipher.encrypt(aes_key)

    payload = base64.b64encode(encrypted_key+cipher_aes.nonce+tag+cipher_text).decode("utf-8")

    print(f"Encrypted data: \n{cipher_text}")
    print(f"Encrypted key: \n{encrypted_key}")
    print(f"Payload: \n{payload}")

    with open("test.txt","w",encoding="utf-8") as f:
        f.write(payload)

    #end sender side

    print("starting receiver side\n\n")
    with open("test.txt","r",encoding="utf-8") as f:
        data = base64.b64decode(f.read())
    
    encrypted_key_r,data = data[:256] ,data[256:]
    nonce,tag_r,cipher_text_r = data[:16],data[16:32],data[32:]

    r_rsa_chipher = PKCS1_OAEP.new(receiver_key)
    decryted_key = r_rsa_chipher.decrypt(encrypted_key)

    dec_aes_cipher = AES.new(decryted_key,AES.MODE_GCM,nonce=nonce)
    decryted_compressed_data = dec_aes_cipher.decrypt_and_verify(cipher_text_r,tag_r)

    decryted_decompressed_data = zlib.decompress(decryted_compressed_data)

    print(f"decrypted data and sig \n\n {decryted_decompressed_data}")

    received_msg, received_signature = decryted_decompressed_data.rsplit(b"||",1)
    
    try :
        pkcs1_15.new(sender_key.public_key()).verify(
            SHA256.new(received_msg),received_signature
        )
        status = "SUCCESS"
    except:
        status = "FAILED"

    print("MESSAGE: ",received_msg.decode("utf-8"))
    print("STATUS: ",status)



sender_key = RSA.generate(2048)
receiver_key = RSA.generate(2048)

text = "hi"
pgp_system(text,sender_key,receiver_key)