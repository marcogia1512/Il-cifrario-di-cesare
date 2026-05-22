def encrypt_character(character, key):
    if character.isalpha():
        if character.isupper():
            base = 65
        else:
            base = 97
        ascii_code = ord(character)
        number = ascii_code - base
        key_number = (number + key) % 26
        character_ascii = key_number + base
        encrypt_char = chr(character_ascii)
        return encrypt_char
    else:
        return character

def encrypt(text:str, key:int)->str:
    result = ''
    for character in text:
        encrypted_char = encrypt_character(character, key)
        result += encrypted_char
    return result

def main():
    type_work = input("Do you want to encrypt or decrypt?: ")

    key = int(input("Insert a number: "))

    if type_work.lower() == "decrypt":
        key = -key

    text = input("Write something: ")

    result = encrypt(text, key)
    print(result)

if __name__ == "__main__":
    main()
















