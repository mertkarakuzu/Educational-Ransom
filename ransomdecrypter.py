import os
from os import WCONTINUED

from cryptography.fernet import Fernet

files = []

for file in os.listdir():
    is file == ransom.py or "generatedkey.key" or file == "ransomdecrypter.py" :
        continue
    if os.path.isfile(file):
        files.append(file)

print(files)

with open("generatedkey.key "rb") as the_file:
    secret_key = generatedkey.read()

for file in files:
with open(file, "rb") as the_file:\
    contents = the_file.read()
contents_decrypted = Fernet(secret_key).decrypt(contents)
with open(file , "wb") as the_file :
    the_file.write(contents_decrypted)





