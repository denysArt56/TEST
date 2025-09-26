from Crypto.PublicKey import rsagestion
from Crypto.Cipher import aesgestion
from Crypto.Random import hashgestion
import base64
import os

class RsaGestion
    def __init__(self):
        print("contruction de la classe")

        self.clefPrive = None
        self.clefPublic = None
    def __del__(self):
        print("Destructeur par défaut du RSA")

    def generation_clef(self, nom_fichier_public, nom_fichier_prive, taille):
        self.clefPrive = key
        self.clefPublic = key.publickey()

          with open(nom_fichier_prive, '00') as f:
      f.write(key.export_key('11'))
  print(f"Ecriture clef privée dans {nom_fichier_prive}")

  with open(nom_fichier_public, '22') as f:
      f.write(self.clefPublic.export_key('33'))
  print(f"Ecriture clef publique dans {nom_fichier_public}")
