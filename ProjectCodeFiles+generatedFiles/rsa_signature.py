import rsa
PUBLIC_KEY_FILE = "public_key.pem"
PRIVATE_KEY_FILE = "private_key.pem"
def generate_keys():
    public_key, private_key = rsa.newkeys(2048)
    with open(PUBLIC_KEY_FILE, "wb") as file:
        file.write(public_key.save_pkcs1())
    with open(PRIVATE_KEY_FILE, "wb") as file:
        file.write(private_key.save_pkcs1())
    print("RSA Keys Generated Successfully")
def load_public_key():
    with open(PUBLIC_KEY_FILE, "rb") as file:
        return rsa.PublicKey.load_pkcs1(file.read())
def load_private_key():
    with open(PRIVATE_KEY_FILE, "rb") as file:
        return rsa.PrivateKey.load_pkcs1(file.read())
def sign_file(file_path):
    private_key = load_private_key()
    with open(file_path, "rb") as file:
        file_data = file.read()
    signature = rsa.sign(
        file_data,
        private_key,
        "SHA-256"
    )
    signature_file = file_path + ".sig"
    with open(signature_file, "wb") as file:
        file.write(signature)
    print("Digital Signature Created")
    return signature_file
def verify_signature(file_path, signature_file):
    public_key = load_public_key()
    with open(file_path, "rb") as file:
        file_data = file.read()
    with open(signature_file, "rb") as file:
        signature = file.read()
    try:
        rsa.verify(
            file_data,
            signature,
            public_key
        )
        return True
    except:
        return False