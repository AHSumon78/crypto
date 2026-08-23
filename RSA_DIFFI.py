def rsa_demo(text,e,d,n):
    block_size = len(str(n))-1
    original_len = len(text)

    reminder = original_len % block_size
    if reminder !=0:
        pad_len = block_size-reminder
        text = text + "0"*pad_len

    chunks = [ int(text[i:i+block_size]) for i in range(0,len(text),block_size)]

    encrypted_chunks = [pow(m,e,n) for m in chunks]

    encrypted_text = "".join(str(m) for m in encrypted_chunks)
    print(f"Encrypted Text: {encrypted_text}")
    decrypted_chunks = [pow(m,d,n) for m in encrypted_chunks]
    plaintext = "".join(str(m).zfill(block_size) for m in decrypted_chunks)
    print(f"Plaintext: {plaintext}")
    print(f"Decrypted: {plaintext[:original_len]}")

n = 3337
e =  79
d = 1019
text ="68823268796666803"

rsa_demo(text,e,d,n)