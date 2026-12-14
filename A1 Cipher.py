# A1 Cipher is a simple substitution cipher that converts each alphabetic character in the user's input text into its corresponding numerical position in the alphabet.
# Language: Python

text = input('Enter the text you want to Encrypt').upper()
number =[]
for character in text:
  if character.isalpha():
   encrypt = ord(character) - ord("A") + 1
   number.append(encrypt)
print(number)
