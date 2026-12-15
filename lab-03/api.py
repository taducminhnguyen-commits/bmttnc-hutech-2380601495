from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.rsa import RSACipher
from cipher.ecc import ECCCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayfairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)


def get_fields(*names):
    """Doc JSON body va kiem tra du cac truong bat buoc. Loi -> (None, response 400)."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None, (jsonify({'error': 'Request body must be JSON'}), 400)
    missing = [n for n in names if n not in data]
    if missing:
        return None, (jsonify({'error': 'Missing field(s): ' + ', '.join(missing)}), 400)
    return data, None


def bad_request(message):
    return jsonify({'error': str(message)}), 400


# ------------------------------------------------------------------
# CAESAR CIPHER ALGORITHM
# ------------------------------------------------------------------
caesar_cipher = CaesarCipher()


@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    data, err = get_fields('plain_text', 'key')
    if err:
        return err
    try:
        key = int(data['key'])
    except (TypeError, ValueError):
        return bad_request('Key must be an integer')
    return jsonify({'encrypted_message': caesar_cipher.encrypt_text(data['plain_text'], key)})


@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    data, err = get_fields('cipher_text', 'key')
    if err:
        return err
    try:
        key = int(data['key'])
    except (TypeError, ValueError):
        return bad_request('Key must be an integer')
    return jsonify({'decrypted_message': caesar_cipher.decrypt_text(data['cipher_text'], key)})


# ------------------------------------------------------------------
# VIGENERE / RAIL FENCE / PLAYFAIR / TRANSPOSITION (bai tap mo rong)
# ------------------------------------------------------------------
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayfairCipher()
transposition_cipher = TranspositionCipher()


def register_classic(name, encrypt_fn, decrypt_fn):
    """Tao 2 route /api/<name>/encrypt va /api/<name>/decrypt dung chung quy uoc payload."""

    def encrypt_view():
        data, err = get_fields('plain_text', 'key')
        if err:
            return err
        try:
            return jsonify({'encrypted_message': encrypt_fn(data['plain_text'], data['key'])})
        except (ValueError, TypeError) as e:
            return bad_request(e)

    def decrypt_view():
        data, err = get_fields('cipher_text', 'key')
        if err:
            return err
        try:
            return jsonify({'decrypted_message': decrypt_fn(data['cipher_text'], data['key'])})
        except (ValueError, TypeError) as e:
            return bad_request(e)

    app.add_url_rule(f'/api/{name}/encrypt', f'{name}_encrypt', encrypt_view, methods=['POST'])
    app.add_url_rule(f'/api/{name}/decrypt', f'{name}_decrypt', decrypt_view, methods=['POST'])


register_classic('vigenere', vigenere_cipher.vigenere_encrypt, vigenere_cipher.vigenere_decrypt)
register_classic('railfence', railfence_cipher.rail_fence_encrypt, railfence_cipher.rail_fence_decrypt)
register_classic('playfair', playfair_cipher.playfair_encrypt, playfair_cipher.playfair_decrypt)
register_classic('transposition', transposition_cipher.encrypt, transposition_cipher.decrypt)


# ------------------------------------------------------------------
# RSA CIPHER ALGORITHM
# ------------------------------------------------------------------
rsa_cipher = RSACipher()


def load_rsa_keys():
    try:
        return rsa_cipher.load_keys(), None
    except FileNotFoundError:
        return None, (jsonify({'error': 'RSA keys not found. Call /api/rsa/generate_keys first'}), 400)


@app.route('/api/rsa/generate_keys', methods=['GET'])
def rsa_generate_keys():
    rsa_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})


@app.route("/api/rsa/encrypt", methods=["POST"])
def rsa_encrypt():
    data, err = get_fields('message', 'key_type')
    if err:
        return err
    keys, err = load_rsa_keys()
    if err:
        return err
    private_key, public_key = keys
    if data['key_type'] == 'public':
        key = public_key
    elif data['key_type'] == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'}), 400
    try:
        encrypted_message = rsa_cipher.encrypt(data['message'], key)
    except OverflowError:
        return bad_request('Message too long for this RSA key size')
    return jsonify({'encrypted_message': encrypted_message.hex()})


@app.route("/api/rsa/decrypt", methods=["POST"])
def rsa_decrypt():
    data, err = get_fields('ciphertext', 'key_type')
    if err:
        return err
    keys, err = load_rsa_keys()
    if err:
        return err
    private_key, public_key = keys
    if data['key_type'] == 'public':
        key = public_key
    elif data['key_type'] == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'}), 400
    try:
        ciphertext = bytes.fromhex(data['ciphertext'])
    except ValueError:
        return bad_request('Ciphertext must be a hex string')
    decrypted_message = rsa_cipher.decrypt(ciphertext, key)
    if decrypted_message is False:
        return bad_request('Decryption failed (wrong key or corrupted ciphertext)')
    return jsonify({'decrypted_message': decrypted_message})


@app.route('/api/rsa/sign', methods=['POST'])
def rsa_sign_message():
    data, err = get_fields('message')
    if err:
        return err
    keys, err = load_rsa_keys()
    if err:
        return err
    private_key, _ = keys
    signature = rsa_cipher.sign(data['message'], private_key)
    return jsonify({'signature': signature.hex()})


@app.route('/api/rsa/verify', methods=['POST'])
def rsa_verify_signature():
    data, err = get_fields('message', 'signature')
    if err:
        return err
    keys, err = load_rsa_keys()
    if err:
        return err
    _, public_key = keys
    try:
        signature = bytes.fromhex(data['signature'])
    except ValueError:
        return jsonify({'is_verified': False})
    is_verified = rsa_cipher.verify(data['message'], signature, public_key)
    return jsonify({'is_verified': is_verified})


# ------------------------------------------------------------------
# ECC CIPHER ALGORITHM
# ------------------------------------------------------------------
ecc_cipher = ECCCipher()


def load_ecc_keys():
    try:
        return ecc_cipher.load_keys(), None
    except FileNotFoundError:
        return None, (jsonify({'error': 'ECC keys not found. Call /api/ecc/generate_keys first'}), 400)


@app.route('/api/ecc/generate_keys', methods=['GET'])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})


@app.route('/api/ecc/sign', methods=['POST'])
def ecc_sign_message():
    data, err = get_fields('message')
    if err:
        return err
    keys, err = load_ecc_keys()
    if err:
        return err
    private_key, _ = keys
    signature = ecc_cipher.sign(data['message'], private_key)
    return jsonify({'signature': signature.hex()})


@app.route('/api/ecc/verify', methods=['POST'])
def ecc_verify_signature():
    data, err = get_fields('message', 'signature')
    if err:
        return err
    keys, err = load_ecc_keys()
    if err:
        return err
    _, public_key = keys
    try:
        signature = bytes.fromhex(data['signature'])
    except ValueError:
        return jsonify({'is_verified': False})
    is_verified = ecc_cipher.verify(data['message'], signature, public_key)
    return jsonify({'is_verified': is_verified})


# main function
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
