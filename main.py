from cryptography.fernet import Fernet

with open("secret.key","rb") as file:
    key = file.read()

cipher = Fernet(key)

with open("notes.txt","rb") as f:
    data = f.read()

encrypted = cipher.encrypt(data)

with open("encrypted_file.txt","wb") as f:
    f.write(encrypted)

print("File Encrypted Successfully")
