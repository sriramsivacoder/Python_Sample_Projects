import hashlib

password=input("Enter the password to Hash: ")

hs=hashlib.sha256()

hs.update(password.encode("utf-8"))

print(f"The hashed password is {hs.hexdigest()}")
