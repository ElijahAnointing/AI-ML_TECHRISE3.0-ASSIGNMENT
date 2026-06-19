#Exercise 1: Your name, your cipher#
# # Store full name

full_name = "Anointing Elijah"

# Get first name
first_name = full_name.split()[0]

# Number of letters in first name
shift = len(first_name)

encrypted = ""

for letter in full_name:

    if letter.isalpha():

        new_letter = chr(((ord(letter.lower()) - 97 + shift) % 26) + 97)

        encrypted += new_letter

    else:
        encrypted += letter

print("Original Name:", full_name)
print("Encrypted Name:", encrypted)

# Decrypt

decrypted = ""

for letter in encrypted:

    if letter.isalpha():

        new_letter = chr(((ord(letter) - 97 - shift) % 26) + 97)

        decrypted += new_letter

    else:
        decrypted += letter

print("Decrypted Name:", decrypted)