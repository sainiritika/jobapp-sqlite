
import hashlib
def hash_password(password:str)->str:
    password_bytes=password.encode('utf-8')
    hashed=hashlib.sha256(password_bytes).hexdigest()
    return hashed
def verify_password(hashed_password,plain_password):
    return hash_password(plain_password)==hashed_password