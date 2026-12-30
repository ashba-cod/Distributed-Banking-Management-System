import hashlib
import os
import hmac

def hash_password(password):
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        100000
    )

    return salt.hex(), password_hash.hex()


def verify_password(password, salt, stored_hash):
    salt_bytes = bytes.fromhex(salt)

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt_bytes,
        100000
    )

    return hmac.compare_digest(
        new_hash.hex(),
        stored_hash
    )


if __name__ == "__main__":
    from getpass import getpass

    password = getpass("Enter test password: ")

    salt, password_hash = hash_password(password)

    print("Password Hashing Test")
    print("---------------------")
    print("Salt:", salt)
    print("Hashed Password:", password_hash)

    if verify_password(password, salt, password_hash):
        print("Login Verification: Successful")
    else:
        print("Login Verification: Failed")