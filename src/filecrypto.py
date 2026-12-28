"""CLI : chiffrement authentifié, empreintes et signatures de fichiers."""
import argparse, getpass, hashlib, os, sys
from pathlib import Path

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MAGIC, SALT, NONCE = b"FCR1", 16, 12


def _key(password: str, salt: bytes) -> bytes:
    return Scrypt(salt=salt, length=32, n=2**15, r=8, p=1).derive(password.encode())


def encrypt(data: bytes, password: str) -> bytes:
    salt, nonce = os.urandom(SALT), os.urandom(NONCE)
    header = MAGIC + salt + nonce  # authentifié mais non chiffré
    return header + AESGCM(_key(password, salt)).encrypt(nonce, data, header)


def decrypt(blob: bytes, password: str) -> bytes:
    size = len(MAGIC) + SALT + NONCE
    if len(blob) < size + 16 or not blob.startswith(MAGIC):
        raise ValueError("format inconnu ou fichier tronqué")
    header = blob[:size]
    salt, nonce = header[4:4 + SALT], header[4 + SALT:]
    try:
        return AESGCM(_key(password, salt)).decrypt(nonce, blob[size:], header)
    except InvalidTag:
        raise ValueError("mot de passe faux ou fichier modifié") from None


def sha256(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def keygen(prefix: Path, password: str) -> None:
    key = ed25519.Ed25519PrivateKey.generate()
    private = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                serialization.BestAvailableEncryption(password.encode()))
    public = key.public_key().public_bytes(serialization.Encoding.PEM,
                                           serialization.PublicFormat.SubjectPublicKeyInfo)
    fd = os.open(f"{prefix}.key.pem", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(private)
    Path(f"{prefix}.pub.pem").write_bytes(public)


def sign(data: bytes, private_pem: bytes, password: str) -> bytes:
    return serialization.load_pem_private_key(private_pem, password.encode()).sign(data)


def verify(data: bytes, signature: bytes, public_pem: bytes) -> bool:
    try:
        serialization.load_pem_public_key(public_pem).verify(signature, data)
        return True
    except InvalidSignature:
        return False


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="filecrypto", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, args in {"encrypt": ["src", "dst"], "decrypt": ["src", "dst"], "hash": ["src"],
                       "keygen": ["prefix"], "sign": ["src", "key", "sig"],
                       "verify": ["src", "pub", "sig"]}.items():
        s = sub.add_parser(name)
        for a in args:
            s.add_argument(a, type=Path)
    a = p.parse_args(argv)
    try:
        if a.cmd == "hash":
            print(sha256(a.src))
        elif a.cmd == "verify":
            ok = verify(a.src.read_bytes(), a.sig.read_bytes(), a.pub.read_bytes())
            print("signature valide" if ok else "signature INVALIDE")
            return 0 if ok else 1
        else:
            pwd = getpass.getpass("Mot de passe : ")
            if a.cmd == "keygen":
                keygen(a.prefix, pwd)
            elif a.cmd == "sign":
                a.sig.write_bytes(sign(a.src.read_bytes(), a.key.read_bytes(), pwd))
            else:
                fn = encrypt if a.cmd == "encrypt" else decrypt
                out = fn(a.src.read_bytes(), pwd)
                with a.dst.open("xb") as f:  # n'écrase jamais un fichier
                    f.write(out)
    except (OSError, ValueError, TypeError) as e:
        print(f"erreur : {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
