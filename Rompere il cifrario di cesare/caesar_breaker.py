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

def brute_force(ciphertext: str) -> list[tuple[int, str]]:
    results = []
    for k in range(26):
        decrypted_text = encrypt(ciphertext, -k)
        results.append((k, decrypted_text))
    return results

def main():
    print("=== ATTACCO BRUTEFORCE AL CIFRARIO DI CESARE ===")
    ciphertext = input("Insert encrypted text: ")
    print("Provando tutte le chiavi possibili...")
    results = brute_force(ciphertext)
    for key, text in results:
        print(f"Chiave {key:2d}: {text}")

if __name__ == "__main__":
    main()


