"""Kiem thu API bang Flask test client:  python -m pytest -q   (chay trong thu muc lab-03)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from api import app


@pytest.fixture(scope="module")
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        assert c.get("/api/rsa/generate_keys").status_code == 200
        assert c.get("/api/ecc/generate_keys").status_code == 200
        yield c


def post(client, url, **payload):
    return client.post(url, json=payload)


def test_caesar(client):
    r = post(client, "/api/caesar/encrypt", plain_text="HUTECH", key="3")
    assert r.get_json()["encrypted_message"] == "KXWHFK"
    r = post(client, "/api/caesar/decrypt", cipher_text="KXWHFK", key="3")
    assert r.get_json()["decrypted_message"] == "HUTECH"
    assert post(client, "/api/caesar/encrypt", plain_text="x", key="abc").status_code == 400


@pytest.mark.parametrize("name,plain,key,expected", [
    ("vigenere", "ATTACKATDAWN", "LEMON", "LXFOPVEFRNHR"),
    ("railfence", "WEAREDISCOVEREDFLEEATONCE", "3", "WECRLTEERDSOEEFEAOCAIVDEN"),
    ("playfair", "Hide the gold in the tree stump", "playfair example", "BMODZBXDNABEKUDMUIXMMOUVIF"),
    ("transposition", "HELLOWORLD", "3", "HLODEORLWL"),
])
def test_classic(client, name, plain, key, expected):
    enc = post(client, f"/api/{name}/encrypt", plain_text=plain, key=key).get_json()["encrypted_message"]
    assert enc == expected
    dec = post(client, f"/api/{name}/decrypt", cipher_text=enc, key=key).get_json()["decrypted_message"]
    assert dec.replace(" ", "").upper() == plain.replace(" ", "").upper()


def test_rsa_encrypt_decrypt(client):
    msg = "Nguyen Trong Minh Hong Phuoc"
    enc = post(client, "/api/rsa/encrypt", message=msg, key_type="public").get_json()["encrypted_message"]
    dec = post(client, "/api/rsa/decrypt", ciphertext=enc, key_type="private").get_json()["decrypted_message"]
    assert dec == msg
    assert post(client, "/api/rsa/decrypt", ciphertext=enc, key_type="public").status_code == 400
    assert post(client, "/api/rsa/encrypt", message=msg, key_type="x").status_code == 400


@pytest.mark.parametrize("algo", ["rsa", "ecc"])
def test_sign_verify(client, algo):
    sig = post(client, f"/api/{algo}/sign", message="HUTECH University").get_json()["signature"]
    ok = post(client, f"/api/{algo}/verify", message="HUTECH University", signature=sig).get_json()
    assert ok["is_verified"] is True
    bad_msg = post(client, f"/api/{algo}/verify", message="HUTECH university", signature=sig).get_json()
    assert bad_msg["is_verified"] is False
    flipped = ("0" if sig[0] != "0" else "1") + sig[1:]
    assert post(client, f"/api/{algo}/verify", message="HUTECH University", signature=flipped).get_json()["is_verified"] is False
    assert post(client, f"/api/{algo}/verify", message="HUTECH University", signature="zz").get_json()["is_verified"] is False
    assert post(client, f"/api/{algo}/verify", message="HUTECH University", signature=sig[:10]).get_json()["is_verified"] is False
