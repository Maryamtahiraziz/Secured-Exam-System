from cryptography.fernet import Fernet
import os
KEY_FILE = "secret.key"
def generate_key():
    """
    Generate AES key and save it in secret.key
    """
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as file:
        file.write(key)
    print("AES Key Generated Successfully")
def load_key():
    """
    Load AES key from secret.key
    """
    if not os.path.exists(KEY_FILE):
        raise FileNotFoundError(
            "secret.key not found. Run generate_key() first."
        )
    with open(KEY_FILE, "rb") as file:
        return file.read()
def encrypt_file(file_path):
    """
    Encrypt a file
    """
    key = load_key()
    cipher = Fernet(key)
    with open(file_path, "rb") as file:
        file_data = file.read()
    encrypted_data = cipher.encrypt(file_data)
    encrypted_file_path = file_path + ".enc"
    with open(encrypted_file_path, "wb") as file:
        file.write(encrypted_data)
    print("File Encrypted Successfully")
    return encrypted_file_path
def decrypt_file(encrypted_file_path):
    """
    Decrypt encrypted file
    """
    key = load_key()
    cipher = Fernet(key)
    with open(encrypted_file_path, "rb") as file:
        encrypted_data = file.read()
    decrypted_data = cipher.decrypt(encrypted_data)
    decrypted_file_path = encrypted_file_path.replace(
        ".enc",
        "_decrypted"
    )
    with open(decrypted_file_path, "wb") as file:
        file.write(decrypted_data)
    print("File Decrypted Successfully")
    return decrypted_file_path
def key_exists():
    """
    Check if key file exists
    """
    return os.path.exists(KEY_FILE)