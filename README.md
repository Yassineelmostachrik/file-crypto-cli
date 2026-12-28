# FileCrypto : chiffrement et signature de fichiers

Outil en ligne de commande (Python) pour chiffrer, hacher et signer des fichiers.

**Statut : en cours.** Les résultats seront ajoutés après exécution.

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

## Utilisation
```bash
pip install -r requirements.txt pytest
python src/filecrypto.py encrypt note.txt note.enc
python src/filecrypto.py decrypt note.enc note.out
python src/filecrypto.py hash note.txt
python src/filecrypto.py keygen moi
python src/filecrypto.py sign note.txt moi.key.pem note.sig
python src/filecrypto.py verify note.txt moi.pub.pem note.sig
```

Tests :

```bash
python -m pytest -q
```

## Limites
- Fichier chargé entièrement en mémoire
- Outil pédagogique, non audité

---
Yassine Elmostachrik, élève ingénieur en cybersécurité (EMSI Casablanca) · [Portfolio](https://yassineelmostachrik.github.io/)
