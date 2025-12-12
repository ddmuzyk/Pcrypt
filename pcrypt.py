import ctypes as ct
import os

lib = ct.CDLL('./crypt.dll')

def pcrypt_generate_hash(password, cost = 4):
    salt = os.urandom(16)

    out_buffer = ct.create_string_buffer(64)
    lib.bcrypt_hash_generator(password, salt, cost, out_buffer)

    hash = out_buffer.value.decode('utf-8')
    return hash