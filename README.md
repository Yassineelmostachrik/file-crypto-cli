# FileCrypto : chiffrement et signature de fichiers

## Présentation
Outil en ligne de commande (Python) pour chiffrer, hacher et signer des fichiers.

**Statut : en cours.** Les résultats seront ajoutés après exécution.

## Objectifs
- Protéger la confidentialité et l'intégrité d'un fichier
- Vérifier son origine par signature

## Fonctionnalités
- Chiffrement AES-256-GCM
- Empreintes SHA-256
- Signatures Ed25519

## Architecture
```mermaid
flowchart LR
  F[Fichier] --> E[AES-256-GCM]
  P[Mot de passe] --> K[scrypt] --> E
  E --> C[Fichier chiffré]
```

## Installation
```bash
pip install -r requirements.txt pytest
```

## Exemples d'utilisation
```bash
python src/filecrypto.py encrypt note.txt note.enc
python src/filecrypto.py decrypt note.enc note.out
python src/filecrypto.py hash note.txt
python src/filecrypto.py keygen moi
python src/filecrypto.py sign note.txt moi.key.pem note.sig
python src/filecrypto.py verify note.txt moi.pub.pem note.sig
```

## Choix techniques
- scrypt ralentit la recherche du mot de passe
- GCM détecte toute modification
- Sel et nonce aléatoires à chaque chiffrement

## Limites assumées
- Fichier chargé entièrement en mémoire
- Outil pédagogique, non audité

## Tests
```bash
python -m pytest -q
```

## Auteur
Yassine Elmostachrik, élève ingénieur en cybersécurité (EMSI Casablanca) · [Portfolio](https://yassineelmostachrik.github.io/)
