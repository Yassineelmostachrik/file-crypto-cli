# FileCrypto — chiffrement et signature de fichiers

## Description
Outil en ligne de commande (Python) pour chiffrer, hacher et signer des fichiers : AES-256-GCM, scrypt, SHA-256, Ed25519.

**Statut : en cours.** Code et guide initiaux ; les résultats seront ajoutés après exécution.

CLI Python : AES-256-GCM (clé dérivée par scrypt), SHA-256, signatures Ed25519.

```bash
pip install -r requirements.txt pytest
python src/filecrypto.py encrypt note.txt note.enc
python src/filecrypto.py decrypt note.enc note.out
python src/filecrypto.py keygen moi
python src/filecrypto.py sign note.txt moi.key.pem note.sig
python src/filecrypto.py verify note.txt moi.pub.pem note.sig
python -m pytest -q
```

## Limites
Fichier chargé entièrement en mémoire ; outil pédagogique, non audité.

## À savoir expliquer
- Pourquoi un sel et un nonce aléatoires ? Que se passe-t-il si un nonce GCM est réutilisé ?
- Pourquoi scrypt plutôt qu'un simple SHA-256 du mot de passe ?
- Différence entre chiffrement, empreinte et signature.
