import pytest
import filecrypto as fc


def test_roundtrip():
    assert fc.decrypt(fc.encrypt(b"secret", "pw"), "pw") == b"secret"


def test_wrong_password():
    with pytest.raises(ValueError):
        fc.decrypt(fc.encrypt(b"secret", "pw"), "autre")


@pytest.mark.parametrize("index", [5, 25, -1])  # sel, nonce, données
def test_tampering_detected(index):
    blob = bytearray(fc.encrypt(b"secret", "pw"))
    blob[index] ^= 1
    with pytest.raises(ValueError):
        fc.decrypt(bytes(blob), "pw")


def test_signature(tmp_path):
    fc.keygen(tmp_path / "k", "pw")
    sig = fc.sign(b"doc", (tmp_path / "k.key.pem").read_bytes(), "pw")
    pub = (tmp_path / "k.pub.pem").read_bytes()
    assert fc.verify(b"doc", sig, pub)
    assert not fc.verify(b"doc modifie", sig, pub)
