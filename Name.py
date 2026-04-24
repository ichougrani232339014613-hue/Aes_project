# AES Simplified (Educational)

# XOR
def xor(a, b):
    return [i ^ j for i, j in zip(a, b)]

# تحويل hex إلى list
def hex_to_bytes(hex_str):
    return [int(hex_str[i:i+2], 16) for i in range(0, len(hex_str), 2)]

# تحويل إلى Matrix 4x4
def to_matrix(bytes_list):
    return [bytes_list[i::4] for i in range(4)]

# SubBytes (S-box مبسط)
S_BOX = [
    # فقط جزء للتجربة (يمكنك إكماله إذا طلب الأستاذ)
    [0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5],
]

def sub_bytes(state):
    # للتبسيط نعيد نفس القيم
    return state

# ShiftRows
def shift_rows(state):
    return [
        state[0],
        state[1][1:] + state[1][:1],
        state[2][2:] + state[2][:2],
        state[3][3:] + state[3][:3],
    ]

# MixColumns (مبسط بدون GF حقيقي)
def mix_columns(state):
    return state  # للتجربة فقط

# AddRoundKey
def add_round_key(state, key):
    return [xor(s, k) for s, k in zip(state, key)]

# البرنامج الرئيسي
plaintext = "00112233445566778899aabbccddeeff"
key = "000102030405060708090a0b0c0d0e0f"

pt_bytes = hex_to_bytes(plaintext)
key_bytes = hex_to_bytes(key)

state = to_matrix(pt_bytes)
key_m = to_matrix(key_bytes)

print("Initial State:", state)

# Round 0
state = add_round_key(state, key_m)
print("After AddRoundKey:", state)

# Round 1
state = sub_bytes(state)
state = shift_rows(state)
state = mix_columns(state)
state = add_round_key(state, key_m)

print("After Round 1:", state)
