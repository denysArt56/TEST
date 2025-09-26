# main.py

import os
from aesgestion import AesGestion

def main():
    aes_gestion = AesGestion()

    # Générer une clé AES et la sauvegarder dans un fichier
    print("Génération de la clé AES...")
    aes_gestion.generate_aes_key()
    aes_gestion.save_aes_key_to_file("aes_key.bin")
    print("Clé AES générée et sauvegardée dans 'aes_key.bin'.")

    # Charger la clé AES depuis le fichier
    print("Chargement de la clé AES depuis le fichier...")
    aes_gestion.load_aes_key_from_file("aes_key.bin")
    print("Clé AES chargée avec succès.")

    # Chiffrement et déchiffrement d'un fichier
    input_file = "example.txt"
    encrypted_file = "encrypted_example.bin"
    decrypted_file = "decrypted_example.txt"

    # Créer un fichier d'exemple à chiffrer
    with open(input_file, "w") as f:
        f.write("Ceci est un fichier d'exemple contenant du texte à chiffrer.")

    print(f"\nChiffrement du fichier '{input_file}'...")
    aes_gestion.encrypt_file(input_file, encrypted_file)
    print(f"Fichier '{input_file}' chiffré et sauvegardé dans '{encrypted_file}'.")

    print(f"\nDéchiffrement du fichier '{encrypted_file}'...")
    aes_gestion.decrypt_file(encrypted_file, decrypted_file)
    print(f"Fichier '{encrypted_file}' déchiffré et sauvegardé dans '{decrypted_file}'.")

    # Chiffrement et déchiffrement d'une chaîne de caractères
    plaintext = "Ceci est une chaîne à chiffrer."
    print(f"\nChiffrement de la chaîne: {plaintext}")
    encrypted_string = aes_gestion.encrypt_string_to_base64(plaintext)
    print(f"Chaîne chiffrée (Base64): {encrypted_string}")

    print("\nDéchiffrement de la chaîne...")
    decrypted_string = aes_gestion.decrypt_string_from_base64(encrypted_string)
    print(f"Chaîne déchiffrée: {decrypted_string}")

if __name__ == "__main__":
    main()


