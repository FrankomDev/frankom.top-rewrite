import os

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

hasher = PasswordHasher()
admin_hash = hasher.hash(str(os.getenv("ADMIN_PASSWORD")))

def is_password_valid(password : str) -> bool:
    try:
        hasher.verify(admin_hash, password)
        return True
    except VerifyMismatchError:
        return False
