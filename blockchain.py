import hashlib
import time
import json
from ecdsa import SigningKey, SECP256k1

class Bloc:
    def __init__(self, index, donnees, hash_precedent, timestamp=None):
        self.index = index
        self.timestamp = timestamp or time.time()
        self.donnees = donnees
        self.hash_precedent = hash_precedent
        self.hash = self.calculer_hash()

    def calculer_hash(self):
        bloc_string = str(self.index) + str(self.timestamp) + str(self.donnees) + str(self.hash_precedent)
        return hashlib.sha256(bloc_string.encode()).hexdigest()

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "donnees": self.donnees,
            "hash_precedent": self.hash_precedent,
            "hash": self.hash
        }

    @staticmethod
    def from_dict(data):
        bloc = Bloc(data["index"], data["donnees"], data["hash_precedent"], data["timestamp"])
        bloc.hash = data["hash"]
        return bloc

class Blockchain:
    def __init__(self, filename="blockchain.json"):
        self.filename = filename
        try:
            with open(self.filename, "r") as f:
                content = f.read().strip()
                if content:
                    data = json.loads(content)
                    self.chaine = [Bloc.from_dict(b) for b in data]
                else:
                    self.chaine = [self.creer_bloc_genese()]
                    self.sauvegarder()
        except FileNotFoundError:
            self.chaine = [self.creer_bloc_genese()]
            self.sauvegarder()

    def creer_bloc_genese(self):
        return Bloc(0, "Bloc de Genèse", "0")

    def dernier_bloc(self):
        return self.chaine[-1]

    def ajouter_bloc(self, donnees):
        bloc_precedent = self.dernier_bloc()
        nouveau_bloc = Bloc(len(self.chaine), donnees, bloc_precedent.hash)
        self.chaine.append(nouveau_bloc)
        self.sauvegarder()
        return nouveau_bloc.to_dict()

    def recalculer_hash_suivants(self, index):
        for i in range(index, len(self.chaine)):
            courant = self.chaine[i]
            if i == 0:
                courant.hash_precedent = "0"
            else:
                courant.hash_precedent = self.chaine[i-1].hash
            courant.hash = courant.calculer_hash()
        self.sauvegarder()

    def chaine_valide(self):
        for i in range(1, len(self.chaine)):
            courant = self.chaine[i]
            precedent = self.chaine[i - 1]
            if courant.hash != courant.calculer_hash() or courant.hash_precedent != precedent.hash:
                return False
        return True

    def sauvegarder(self):
        with open(self.filename, "w") as f:
            json.dump([b.to_dict() for b in self.chaine], f, indent=4)

sk = SigningKey.generate(curve=SECP256k1)

def signer_transaction(transaction):
    return sk.sign(transaction.encode()).hex()

