from flask import Flask, request, jsonify

from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)


def get_fields(*names):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise ValueError("Body phải là JSON")
    missing = [n for n in names if data.get(n) is None]
    if missing:
        raise ValueError("Thiếu trường: " + ", ".join(missing))
    return [str(data[n]) for n in names]


@app.errorhandler(ValueError)
def handle_value_error(error):
    return jsonify({'error': str(error)}), 400


# CAESAR CIPHER ALGORITHM
caesar_cipher = CaesarCipher()


@app.route('/api/caesar/encrypt', methods=['POST'])
def caesar_encrypt():
    plain_text, key = get_fields('plain_text', 'key')
    encrypted_text = caesar_cipher.encrypt_text(plain_text, int(key))
    return jsonify({'encrypted_message': encrypted_text})


@app.route('/api/caesar/decrypt', methods=['POST'])
def caesar_decrypt():
    cipher_text, key = get_fields('cipher_text', 'key')
    decrypted_text = caesar_cipher.decrypt_text(cipher_text, int(key))
    return jsonify({'decrypted_message': decrypted_text})


# VIGENERE CIPHER ALGORITHM
vigenere_cipher = VigenereCipher()


@app.route('/api/vigenere/encrypt', methods=['POST'])
def vigenere_encrypt():
    plain_text, key = get_fields('plain_text', 'key')
    encrypted_text = vigenere_cipher.vigenere_encrypt(plain_text, key)
    return jsonify({'encrypted_text': encrypted_text})


@app.route('/api/vigenere/decrypt', methods=['POST'])
def vigenere_decrypt():
    cipher_text, key = get_fields('cipher_text', 'key')
    decrypted_text = vigenere_cipher.vigenere_decrypt(cipher_text, key)
    return jsonify({'decrypted_text': decrypted_text})


# RAILFENCE CIPHER ALGORITHM
railfence_cipher = RailFenceCipher()


@app.route('/api/railfence/encrypt', methods=['POST'])
def railfence_encrypt():
    plain_text, key = get_fields('plain_text', 'key')
    encrypted_text = railfence_cipher.rail_fence_encrypt(plain_text, int(key))
    return jsonify({'encrypted_text': encrypted_text})


@app.route('/api/railfence/decrypt', methods=['POST'])
def railfence_decrypt():
    cipher_text, key = get_fields('cipher_text', 'key')
    decrypted_text = railfence_cipher.rail_fence_decrypt(cipher_text, int(key))
    return jsonify({'decrypted_text': decrypted_text})


# PLAYFAIR CIPHER ALGORITHM
playfair_cipher = PlayFairCipher()


@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_creatematrix():
    key, = get_fields('key')
    playfair_matrix = playfair_cipher.create_playfair_matrix(key)
    return jsonify({'playfair_matrix': playfair_matrix})


@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    plain_text, key = get_fields('plain_text', 'key')
    matrix = playfair_cipher.create_playfair_matrix(key)
    encrypted_text = playfair_cipher.playfair_encrypt(plain_text, matrix)
    return jsonify({'encrypted_text': encrypted_text})


@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    cipher_text, key = get_fields('cipher_text', 'key')
    matrix = playfair_cipher.create_playfair_matrix(key)
    decrypted_text = playfair_cipher.playfair_decrypt(cipher_text, matrix)
    return jsonify({'decrypted_text': decrypted_text})


# TRANSPOSITION CIPHER ALGORITHM
transposition_cipher = TranspositionCipher()


@app.route('/api/transposition/encrypt', methods=['POST'])
def transposition_encrypt():
    plain_text, key = get_fields('plain_text', 'key')
    encrypted_text = transposition_cipher.encrypt(plain_text, int(key))
    return jsonify({'encrypted_text': encrypted_text})


@app.route('/api/transposition/decrypt', methods=['POST'])
def transposition_decrypt():
    cipher_text, key = get_fields('cipher_text', 'key')
    decrypted_text = transposition_cipher.decrypt(cipher_text, int(key))
    return jsonify({'decrypted_text': decrypted_text})


# main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
