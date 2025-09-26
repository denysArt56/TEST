from  hashgestion import  HashGestion

h = HashGestion()

fichier = "test.txt"
print(h.calculate_sha256("test"))

empreinte = h.calculate_file_sha256(fichier)


print(f"le hash de {fichier} : {empreinte}")

monStr = h.calculate_sha256("Test chaine")
print(f"SHA  : f{monStr}")
