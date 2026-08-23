import math

# --- 1. Caesar Cipher (Handles Caesar & Polygram Block Shifting) ---
def caesar(text, shift, decrypt=False):
    if decrypt:
        shift = -shift
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)

# --- 2. Transposition Cipher (Single & Double Transposition) ---
def transposition_encrypt(text, width):
    columns = [''] * width
    for i, char in enumerate(text):
        columns[i % width] += char
    return "".join(columns)

def transposition_decrypt(text, width):
    num_cols = width
    num_rows = math.ceil(len(text) / width)
    num_full_cols = len(text) % width
    
    matrix = [''] * num_cols
    idx = 0
    for col in range(num_cols):
        col_length = num_rows if (col < num_full_cols or num_full_cols == 0) else num_rows - 1
        matrix[col] = text[idx : idx + col_length]
        idx += col_length
        
    plaintext = []
    for row in range(num_rows):
        for col in range(num_cols):
            if row < len(matrix[col]):
                plaintext.append(matrix[col][row])
    return "".join(plaintext)

# --- 3. One-Time Pad (OTP) Cipher ---
def one_time_pad(text, key, decrypt=False):
    result = []
    for i, char in enumerate(text):
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            t_val = ord(char) - base
            k_val = ord(key[i % len(key)].upper()) - ord('A')
            
            if decrypt:
                res_val = (t_val - k_val) % 26
            else:
                res_val = (t_val + k_val) % 26
                
            result.append(chr(res_val + base))
        else:
            result.append(char)
    return "".join(result)


# ==========================================
# TEST CASES / LAB EXAM DEMO
# ==========================================

print("=== 1. Caesar Cipher (Problem 1) ===")
pt1 = "Computer Science"
enc1 = caesar(pt1, 3)
dec1 = caesar(enc1, 3, decrypt=True)
print(f"Encrypted: {enc1} | Decrypted: {dec1}\n")

print("=== 2. Transposition Cipher (Problem 3) ===")
pt3 = "DEPARTMENT OF COMPUTER SCIENCE"
width = 5
enc3 = transposition_encrypt(pt3, width)
dec3 = transposition_decrypt(enc3, width)
print(f"Encrypted: {enc3} | Decrypted: {dec3}\n")

print("=== 3. Double Transposition Cipher (Problem 4) ===")
enc4_step1 = transposition_encrypt(pt3, width)
enc4_final = transposition_encrypt(enc4_step1, width)
dec4_step1 = transposition_decrypt(enc4_final, width)
dec4_final = transposition_decrypt(dec4_step1, width)
print(f"Double Encrypted: {enc4_final} | Decrypted: {dec4_final}\n")

print("=== 4. One Time Pad Cipher (Problem 5) ===")
pt5 = "HELLO"
key = "XMCKL"  # Large random key
enc5 = one_time_pad(pt5, key)
dec5 = one_time_pad(enc5, key, decrypt=True)
print(f"Encrypted: {enc5} | Decrypted: {dec5}\n")

print("=== 5. Combined Cipher (Set-A Question 1: Caesar + Transposition) ===")
pt_set_a = "Computer Science"
# Encryption: Caesar followed by Transposition
enc_combined = transposition_encrypt(caesar(pt_set_a, 3), 5)
# Decryption: Reverse Transposition followed by Reverse Caesar
dec_combined = caesar(transposition_decrypt(enc_combined, 5), 3, decrypt=True)
print(f"Combined Encrypted: {enc_combined}")
print(f"Combined Decrypted: {dec_combined}")