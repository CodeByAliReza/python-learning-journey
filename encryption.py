import random
import string

 
chars = string.ascii_letters + string.digits+' '
chars = list(chars)
key = chars.copy()
random.shuffle(chars)

cypher_text = ''

#encryption
text = input('Enter any String == ')

for letter in text:
    index = chars.index(letter)
    cypher_text = cypher_text + key[index]

print(text)
print(cypher_text)

#decryption

text = input('Enter same Cipher to decrypt == ')
plain_text=''
for letter in text:
    index = key.index(letter)
    plain_text = plain_text + chars[index]

print(text)
print(plain_text)



