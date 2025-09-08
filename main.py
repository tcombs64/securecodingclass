from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# -------------------------------
# Role-Based Access Control (RBAC)
# -------------------------------
users = {
    "alice": "admin",
    "bob": "user"
}

def login(username):
    role = users.get(username)
    if not role:
        print("❌ Login failed!")
        return None
    print(f"✅ Welcome {username}! You are logged in as: {role}")
    return role

def access_dashboard(role):
    if role == "admin":
        print("🔐 Admin Dashboard: Manage users and view all data.")
    elif role == "user":
        print("👤 User Dashboard: View your personal data.")
    else:
        print("🚫 Access denied.")


# -------------------------------
# Symmetric Encryption (AES/Fernet)
# -------------------------------
def symmetric_demo():
    print("\n=== Symmetric Encryption Demo (Fernet/AES) ===")
    key = Fernet.generate_key()
    cipher = Fernet(key)

    message = b"Hello, this is a secret symmetric message!"
    encrypted = cipher.encrypt(message)
    decrypted = cipher.decrypt(encrypted)

    print("Key:", key.decode())
    print("Input:", message.decode())
    print("Encrypted:", encrypted.decode())
    print("Decrypted:", decrypted.decode())


# -------------------------------
# Asymmetric Encryption (RSA)
# -------------------------------
def asymmetric_demo():
    print("\n=== Asymmetric Encryption Demo (RSA) ===")
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()

    message = b"Hello with RSA encryption!"
    encrypted = public_key.encrypt(
        message,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(),
                     label=None)
    )
    decrypted = private_key.decrypt(
        encrypted,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(),
                     label=None)
    )

    print("Public Key:", public_key)
    print("Input:", message.decode())
    print("Encrypted:", encrypted[:60], "...")  # print partial ciphertext for readability
    print("Decrypted:", decrypted.decode())


# -------------------------------
# Main Program
# -------------------------------
if __name__ == "__main__":
    print("=== RBAC + Encryption Demo ===")
    role = login("alice")   # Change to "bob" to test user role
    if role:
        access_dashboard(role)

    symmetric_demo()
    asymmetric_demo()
