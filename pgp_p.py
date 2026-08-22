import hashlib
import zlib
import base64

def get_hash(text):
    return int(hashlib.sha256(text.encode()).hexdigest(),16)%1000

def rsa_process(data,key,n):
    return pow(data,key,n)

def sym_cipher(text,key):
    return bytes([b^key for b in text])

def pgp_system(message,sym_key,sender_pr,sender_pb,receiver_pr,receiver_pb, n):
    #Sender side
    #step 1 (hash)
    msg_hash = get_hash(message)
    #step 2 (signature)
    signature = rsa_process(msg_hash,sender_pr,n)
    #step 3 (combined data + signature)
    combined_data = f"{message}||{signature}"
    #step 4 compress data
    combined_data_z = zlib.compress(combined_data.encode("utf-8"))
    #step 5 encrypt data
    encrypted_combined_data_z = sym_cipher(combined_data_z,sym_key)
    encrypted_sym_key = rsa_process(sym_key,receiver_pb,n)
    base64_encrypted_data = base64.b64encode(encrypted_combined_data_z).decode("utf-8")

    print(f"[ENCRYPTED COMBINED DATA]: {base64_encrypted_data}")
    print(f"[ENCRIPTED SYMMETRIC KEY]: {encrypted_sym_key} \n these data send to receiver over the network \n")

    with open("network.txt","w",encoding="utf-8") as f:
        f.write(base64_encrypted_data +"\n")
        f.write(str(encrypted_sym_key)+"\n")

    
    #RECEIVER SIDE
    with open("network.txt","r",encoding="utf-8") as f:
        lines = f.read().split("\n")
        base64_encrypted_data_f = lines[0]
        encrypted_sym_key_f = int(lines[1])
    # step 6 decrypt session key
    encrypted_combined_data_z_f = base64.b64decode(base64_encrypted_data_f)
    decrypted_sym_key = rsa_process(encrypted_sym_key_f,receiver_pr,n)
    # step 7 decrypt combined data
    decrypted_combined_data_z = sym_cipher(encrypted_combined_data_z_f,decrypted_sym_key)
    # step 8 decompress data
   
    decrypted_combined_data = zlib.decompress(decrypted_combined_data_z).decode("utf-8")
    #step separate data , signature
    message,signature = decrypted_combined_data.split("||")

    # check integrity and autheticity
    new_msg_hash = get_hash(message)
    retrived_hash = rsa_process(int(signature),sender_pb,n)
    print(f"{'SUCCESS' if new_msg_hash==retrived_hash else 'FAILED'}")

n= 3233

s_pr,s_pb = 2753,17
r_pr,r_pb = 1783,7
pgp_system("cse",42,s_pr,s_pb,r_pr,r_pb,n)



