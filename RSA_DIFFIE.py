def rsa_demo(text,e,d,n):
    block_size = len(str(n))-1
    original_len = len(text)

    reminder = original_len % block_size
    if reminder !=0:
        pad_len = block_size - reminder
        text = text + "0"*pad_len

    chunks = [int(text[i:i+block_size])for i in range(0,len(text),block_size)]

    encrypted_chunks = [pow(m,e,n) for m in chunks]
    decrypted_chunks = [pow(m,d,n)for m in encrypted_chunks]

    c= "".join(str(c) for c in encrypted_chunks)
    print(c)
    p = "".join(str(m).zfill(block_size) for m in decrypted_chunks)
    p = p[:original_len]
    print(p)

text = "68823268796666803"
e=79
d=1019
n = 3337
rsa_demo(text,e,d,n)
def diffie_hellman_demo(p,g,a_priv,b_priv):
    a_pub = pow(g,a_priv,p)
    b_pub = pow(g,b_priv,p)

    print(a_pub)
    print(b_pub)
    k_a = pow(b_pub,a_priv,p)
    k_b = pow(a_pub,b_priv,p)
    print(k_a)
    print(k_b)

diffie_hellman_demo(23,5,6,7)