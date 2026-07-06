import json
import datetime
import hashlib
import base64
import twofish
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

# Cybernetics class definition
class Cybernetics:
    def __init__(self):
        self.logs = []

    def log_operation(self, label, encrypted_value):
        self.logs.append({
            'timestamp': str(datetime.datetime.now()),
            'label': label,
            'encrypted_value': encrypted_value
        })

    def get_feedback(self):
        return f"Total encrypted fields processed: {len(self.logs)}"


# Key generation helper function
def generate_project_key():
    """Generate a cryptographic key for a project"""
    return get_random_bytes(16)


def encode_key(key_bytes):
    """Encode key bytes to base64 string for storage"""
    return base64.b64encode(key_bytes).decode('utf-8')


def decode_key(encoded_key):
    """Decode base64 key string to bytes for use"""
    return base64.b64decode(encoded_key)


def get_or_create_key(hydra_object, key_field):
    """
    Get existing key or generate a new one for a project.
    
    Args:
        hydra_object: The hydra project object
        key_field: The field name storing the key (e.g., 'aqua_decryption_key')
    
    Returns:
        Tuple: (encoded_key_string, decoded_key_bytes)
    """
    existing_key = getattr(hydra_object, key_field, None)
    
    if existing_key and existing_key.strip():
        # Key already exists, use it
        try:
            decoded = decode_key(existing_key)
            return existing_key, decoded
        except Exception as e:
            print(f"Error decoding existing key: {str(e)}")
            # If decoding fails, generate a new key
            new_key_bytes = generate_project_key()
            new_key_encoded = encode_key(new_key_bytes)
            setattr(hydra_object, key_field, new_key_encoded)
            hydra_object.save()
            return new_key_encoded, new_key_bytes
    else:
        # No key exists, generate one
        new_key_bytes = generate_project_key()
        new_key_encoded = encode_key(new_key_bytes)
        setattr(hydra_object, key_field, new_key_encoded)
        hydra_object.save()
        return new_key_encoded, new_key_bytes


# Encrypt data using Twofish
def encrypt_data(plain_text, key):
    cipher = twofish.Twofish(key)
    padded_text = pad(plain_text.encode('utf-8'), 16)
    encrypted_blocks = []

    for i in range(0, len(padded_text), 16):
        block = padded_text[i:i+16]
        encrypted_block = cipher.encrypt(block)
        encrypted_blocks.append(encrypted_block)

    return base64.b64encode(b''.join(encrypted_blocks)).decode('utf-8')


# Decrypt data using Twofish
def decrypt_data(encrypted_data, key):
    encrypted_data_bytes = base64.b64decode(encrypted_data)
    cipher = twofish.Twofish(key)
    decrypted_blocks = []

    for i in range(0, len(encrypted_data_bytes), 16):
        block = encrypted_data_bytes[i:i+16]
        decrypted_block = cipher.decrypt(block)
        decrypted_blocks.append(decrypted_block)

    decrypted_padded = b''.join(decrypted_blocks)
    try:
        return unpad(decrypted_padded, 16).decode('utf-8').strip()
    except ValueError:
        raise ValueError("Decrypted data is not valid or padding is incorrect")
