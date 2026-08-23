import math
def caesar_cipher(text, shift, decrypt = False):
    if decrypt:
        shift = -shift
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char)-base+shift)%26+base))
        else:
            result.append(char)
    return "".join(result)
def transposition_encrypt(text,width):
    columns =['']*width
    for i,char in enumerate(text):
        columns[i%width]+=char
    return "".join(columns)

def transposition_decrypt(text,width):
    num_cols = width
    num_rows = math.ceil(len(text)/width)
    num_full_cols = len(text)%width

    matrix = ['']*num_cols

    idx =0
    for col in range(num_cols):
        col_length = num_rows if (col<num_full_cols or num_full_cols == 0) else num_rows-1
        matrix[col]=text[idx:idx+col_length]
        idx += col_length
    plaintext = []
    for row in range(num_rows):
        for col in range(num_cols):
            if row < len(matrix[col]):
                plaintext.append(matrix[col][row])
    return "".join(plaintext)
def one_time_pade(text, key,decrypt=False):
    result=[]
    for i,char in enumerate(text):
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            t_val = ord(char)-base
            k_val = ord(key[i%len(key)].upper())-ord('A')

            if decrypt:
                res_val = (t_val-k_val)%26
            else:
                res_val = (t_val+k_val)%26
            result.append(chr(res_val+base))
        else:
            result.append(char)
    return "".join(result)
text = "SUmON+Manju"
key = "hgfhghjjkhghgjhg"
c=transposition_encrypt(text,4)
print(c)
print(transposition_decrypt(c,4))
c=one_time_pade(text,key)
print(c)
print(one_time_pade(c,key,True))


