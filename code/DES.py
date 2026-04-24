plaintext = input('Plaintext: ')
key = input('Key: ')

# ____________________________________________________
IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17,  9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7,
]

IP_INV = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41,  9, 49, 17, 57, 25,
]

PC1 = [
    57, 49, 41, 33, 25, 17,  9,
     1, 58, 50, 42, 34, 26, 18,
    10,  2, 59, 51, 43, 35, 27,
    19, 11,  3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
     7, 62, 54, 46, 38, 30, 22,
    14,  6, 61, 53, 45, 37, 29,
    21, 13,  5, 28, 20, 12,  4,
]

SHIFT_SCHEDULE = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

PC2 = [
    14, 17, 11, 24,  1,  5,
     3, 28, 15,  6, 21, 10,
    23, 19, 12,  4, 26,  8,
    16,  7, 27, 20, 13,  2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
]

E = [
    32,  1,  2,  3,  4,  5,
     4,  5,  6,  7,  8,  9,
     8,  9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32,  1,
]

P = [
    16,  7, 20, 21, 29, 12, 28, 17,
     1, 15, 23, 26,  5, 18, 31, 10,
     2,  8, 24, 14, 32, 27,  3,  9,
    19, 13, 30,  6, 22, 11,  4, 25,
]

S_BOXES = [
    # S1
    [
        [14,  4, 13,  1,  2, 15, 11,  8,  3, 10,  6, 12,  5,  9,  0,  7],
        [ 0, 15,  7,  4, 14,  2, 13,  1, 10,  6, 12, 11,  9,  5,  3,  8],
        [ 4,  1, 14,  8, 13,  6,  2, 11, 15, 12,  9,  7,  3, 10,  5,  0],
        [15, 12,  8,  2,  4,  9,  1,  7,  5, 11,  3, 14, 10,  0,  6, 13],
    ],
    # S2
    [
        [15,  1,  8, 14,  6, 11,  3,  4,  9,  7,  2, 13, 12,  0,  5, 10],
        [ 3, 13,  4,  7, 15,  2,  8, 14, 12,  0,  1, 10,  6,  9, 11,  5],
        [ 0, 14,  7, 11, 10,  4, 13,  1,  5,  8, 12,  6,  9,  3,  2, 15],
        [13,  8, 10,  1,  3, 15,  4,  2, 11,  6,  7, 12,  0,  5, 14,  9],
    ],
    # S3
    [
        [10,  0,  9, 14,  6,  3, 15,  5,  1, 13, 12,  7, 11,  4,  2,  8],
        [13,  7,  0,  9,  3,  4,  6, 10,  2,  8,  5, 14, 12, 11, 15,  1],
        [13,  6,  4,  9,  8, 15,  3,  0, 11,  1,  2, 12,  5, 10, 14,  7],
        [ 1, 10, 13,  0,  6,  9,  8,  7,  4, 15, 14,  3, 11,  5,  2, 12],
    ],
    # S4
    [
        [ 7, 13, 14,  3,  0,  6,  9, 10,  1,  2,  8,  5, 11, 12,  4, 15],
        [13,  8, 11,  5,  6, 15,  0,  3,  4,  7,  2, 12,  1, 10, 14,  9],
        [10,  6,  9,  0, 12, 11,  7, 13, 15,  1,  3, 14,  5,  2,  8,  4],
        [ 3, 15,  0,  6, 10,  1, 13,  8,  9,  4,  5, 11, 12,  7,  2, 14],
    ],
    # S5
    [
        [ 2, 12,  4,  1,  7, 10, 11,  6,  8,  5,  3, 15, 13,  0, 14,  9],
        [14, 11,  2, 12,  4,  7, 13,  1,  5,  0, 15, 10,  3,  9,  8,  6],
        [ 4,  2,  1, 11, 10, 13,  7,  8, 15,  9, 12,  5,  6,  3,  0, 14],
        [11,  8, 12,  7,  1, 14,  2, 13,  6, 15,  0,  9, 10,  4,  5,  3],
    ],
    # S6
    [
        [12,  1, 10, 15,  9,  2,  6,  8,  0, 13,  3,  4, 14,  7,  5, 11],
        [10, 15,  4,  2,  7, 12,  9,  5,  6,  1, 13, 14,  0, 11,  3,  8],
        [ 9, 14, 15,  5,  2,  8, 12,  3,  7,  0,  4, 10,  1, 13, 11,  6],
        [ 4,  3,  2, 12,  9,  5, 15, 10, 11, 14,  1,  7,  6,  0,  8, 13],
    ],
    # S7
    [
        [ 4, 11,  2, 14, 15,  0,  8, 13,  3, 12,  9,  7,  5, 10,  6,  1],
        [13,  0, 11,  7,  4,  9,  1, 10, 14,  3,  5, 12,  2, 15,  8,  6],
        [ 1,  4, 11, 13, 12,  3,  7, 14, 10, 15,  6,  8,  0,  5,  9,  2],
        [ 6, 11, 13,  8,  1,  4, 10,  7,  9,  5,  0, 15, 14,  2,  3, 12],
    ],
    # S8
    [
        [13,  2,  8,  4,  6, 15, 11,  1, 10,  9,  3, 14,  5,  0, 12,  7],
        [ 1, 15, 13,  8, 10,  3,  7,  4, 12,  5,  6, 11,  0, 14,  9,  2],
        [ 7, 11,  4,  1,  9, 12, 14,  2,  0,  6, 10, 13, 15,  3,  5,  8],
        [ 2,  1, 14,  7,  4, 10,  8, 13, 15, 12,  9,  0,  3,  5,  6, 11],
    ],
]

# ___________________________________________________
# blocks

def split_sentence_into_blocks(word, size: int = 8):
    return [word[i:i + size] for i in range(0, len(word), size)]


def pad_block(blocks_to_padding):
    for i in range(len(blocks_to_padding)):
        if len(blocks_to_padding[i]) < 8:
            blocks_to_padding[i] = str(blocks_to_padding[i]) + ('0' * (8 - len(blocks_to_padding[i])))
    return blocks_to_padding


def elements_to_binary(blocks_to_bin):
    l1 = []
    for block in blocks_to_bin:
        a = []
        for element in block:
            bin_form = format(ord(element), '08b')
            a.append(bin_form)
        l1.append(a)
    return l1


def join_blocks_into_64bit(ready_form):
    blocks_64_bit = []
    for block in ready_form:
        result = [''.join(block)]
        blocks_64_bit.append(result)
    return blocks_64_bit


def apply_permutation_table(bits: str, table: list) -> str:
    bits_list = list(bits)
    return ''.join(bits_list[table[i] - 1] for i in range(len(table)))


def apply_IP(blocks_to_perm):
    permuted_list = []
    for block in blocks_to_perm:
        permuted = apply_permutation_table(block[0], IP)
        permuted_list.append([permuted])
    return permuted_list


def divide_into_l_r(blocks_list):
    l0_r0 = []
    for i in blocks_list:
        half = len(i[0]) // 2
        l = [i[0][:half], i[0][half:]]
        l0_r0.append(l)
    return l0_r0


def pipeline_blocks(text):
    blocks = split_sentence_into_blocks(text)
    padded_blocks = pad_block(blocks)
    binary_elements_blocks = elements_to_binary(padded_blocks)
    binary_blocks = join_blocks_into_64bit(binary_elements_blocks)
    permuted_blocks = apply_IP(binary_blocks)
    l0_r0 = divide_into_l_r(permuted_blocks)
    return l0_r0


# ___________________________________________________
# Keys

def check_key(key):
    if len(key) < 8:
        key = pad_block([key])[0]
    else:
        key = key[:8]
    return [key]


def permutation_key(bits: str, table: list) -> str:
    return apply_permutation_table(bits, table)


def key_creating(c: str, d: str) -> list:
    keys = []
    for shift in SHIFT_SCHEDULE:
        c = c[shift:] + c[:shift]
        d = d[shift:] + d[:shift]
        cd = c + d
        key_48 = permutation_key(cd, PC2)
        keys.append(key_48)
    return keys


def pipeline_key(key):
    key = check_key(key)
    binary_key = elements_to_binary(key)
    key_64 = join_blocks_into_64bit(binary_key)
    key_56 = permutation_key(key_64[0][0], PC1)
    c0, d0 = key_56[:28], key_56[28:]
    keys = key_creating(c0, d0)
    return keys


# ___________________________________________________

def xor(a: str, b: str) -> str:
    return ''.join('0' if x == y else '1' for x, y in zip(a, b))


def expand_R(r: str) -> str:
    return apply_permutation_table(r, E)


def apply_sboxes(bits_48: str) -> str:
    result = ''
    for i in range(8):
        chunk = bits_48[i * 6:(i + 1) * 6]   # 6
        row = int(chunk[0] + chunk[5], 2)
        col = int(chunk[1:5], 2)
        val = S_BOXES[i][row][col]
        result += format(val, '04b')           # 4
    return result


def feistel_f(r: str, key_48: str) -> str:
    r_expanded = expand_R(r)
    xored = xor(r_expanded, key_48)
    sbox_out = apply_sboxes(xored)
    return apply_permutation_table(sbox_out, P)


# ___________________________________________________


def des_rounds(l: str, r: str, round_keys: list) -> tuple:
    for i in range(16):
        f_result = feistel_f(r, round_keys[i])
        new_r = xor(l, f_result)
        l = r
        r = new_r
    return l, r


def des_rounds_decrypt(l: str, r: str, round_keys: list) -> tuple:
    return des_rounds(l, r, list(reversed(round_keys)))


# ___________________________________________________


def apply_IP_inv(bits: str) -> str:
    return apply_permutation_table(bits, IP_INV)


def bits_to_text(bits: str) -> str:
    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i + 8]
        chars.append(chr(int(byte, 2)))
    return ''.join(chars)


# ___________________________________________________

def encrypt_block(l: str, r: str, round_keys: list) -> str:
    l, r = des_rounds(l, r, round_keys)
    combined = r + l
    return apply_IP_inv(combined)


def decrypt_block(ciphertext_bits: str, round_keys: list) -> str:
    permuted = apply_permutation_table(ciphertext_bits, IP)
    l, r = permuted[:32], permuted[32:]
    l, r = des_rounds_decrypt(l, r, round_keys)
    combined = r + l
    return apply_IP_inv(combined)


def encrypt(plaintext: str, key: str) -> tuple:
    round_keys = pipeline_key(key)
    blocks = pipeline_blocks(plaintext)   # [[L0, R0], [L0, R0], ...]

    ciphertext_bits = ''
    for block in blocks:
        l, r = block[0], block[1]
        ciphertext_bits += encrypt_block(l, r, round_keys)

    hex_result = hex(int(ciphertext_bits, 2))[2:].upper()
    hex_result = hex_result.zfill(len(ciphertext_bits) // 4)
    return ciphertext_bits, hex_result


def decrypt(ciphertext_hex: str, key: str) -> str:
    round_keys = pipeline_key(key)

    ciphertext_bits = bin(int(ciphertext_hex, 16))[2:].zfill(len(ciphertext_hex) * 4)

    bit_blocks = [ciphertext_bits[i:i + 64] for i in range(0, len(ciphertext_bits), 64)]

    plaintext_bits = ''
    for block in bit_blocks:
        plaintext_bits += decrypt_block(block, round_keys)

    return bits_to_text(plaintext_bits)


# ___________________________________________________

print('\n--- DES ---')
encrypted_bits, encrypted_hex = encrypt(plaintext, key)
print(f'Encrypted (BIN): {encrypted_bits}')
print(f'Encrypted (HEX): {encrypted_hex}')

decrypted = decrypt(encrypted_hex, key)
print(f'Decrypted:      {decrypted}')

original = plaintext.ljust(((len(plaintext) - 1) // 8 + 1) * 8, '0')
print(f'Orig: {original}')
print(f'Same with orig after decryption : {decrypted == original}')