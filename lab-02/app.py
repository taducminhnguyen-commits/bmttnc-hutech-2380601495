from flask import Flask, render_template, request
from markupsafe import escape

from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayFairCipher()
transposition_cipher = TranspositionCipher()


def show_result(label, text, key, result):
    # escape() chống chèn mã HTML/JavaScript (XSS) từ dữ liệu người dùng
    return f"text: {escape(text)}<br/>key: {escape(key)}<br/>{label}: {escape(result)}"


def read_form(mode):
    if mode == "encrypt":
        return request.form['inputPlainText'], request.form['inputKeyPlain']
    return request.form['inputCipherText'], request.form['inputKeyCipher']


@app.errorhandler(ValueError)
def handle_value_error(error):
    return f"Lỗi: {escape(error)}", 400


@app.route("/")
def home():
    return render_template('index.html')


# CAESAR
@app.route("/caesar")
def caesar():
    return render_template('caesar.html')


@app.route("/encrypt", methods=['POST'])
def caesar_encrypt():
    text, key = read_form("encrypt")
    result = caesar_cipher.encrypt_text(text, int(key))
    return show_result("encrypted text", text, key, result)


@app.route("/decrypt", methods=['POST'])
def caesar_decrypt():
    text, key = read_form("decrypt")
    result = caesar_cipher.decrypt_text(text, int(key))
    return show_result("decrypted text", text, key, result)


# VIGENERE
@app.route("/vigenere")
def vigenere():
    return render_template('vigenere.html')


@app.route("/vigenere/encrypt", methods=['POST'])
def vigenere_encrypt():
    text, key = read_form("encrypt")
    result = vigenere_cipher.vigenere_encrypt(text, key)
    return show_result("encrypted text", text, key, result)


@app.route("/vigenere/decrypt", methods=['POST'])
def vigenere_decrypt():
    text, key = read_form("decrypt")
    result = vigenere_cipher.vigenere_decrypt(text, key)
    return show_result("decrypted text", text, key, result)


# RAIL FENCE
@app.route("/railfence")
def railfence():
    return render_template('railfence.html')


@app.route("/railfence/encrypt", methods=['POST'])
def railfence_encrypt():
    text, key = read_form("encrypt")
    result = railfence_cipher.rail_fence_encrypt(text, int(key))
    return show_result("encrypted text", text, key, result)


@app.route("/railfence/decrypt", methods=['POST'])
def railfence_decrypt():
    text, key = read_form("decrypt")
    result = railfence_cipher.rail_fence_decrypt(text, int(key))
    return show_result("decrypted text", text, key, result)


# PLAYFAIR
@app.route("/playfair")
def playfair():
    return render_template('playfair.html')


@app.route("/playfair/encrypt", methods=['POST'])
def playfair_encrypt():
    text, key = read_form("encrypt")
    matrix = playfair_cipher.create_playfair_matrix(key)
    result = playfair_cipher.playfair_encrypt(text, matrix)
    return show_result("encrypted text", text, key, result)


@app.route("/playfair/decrypt", methods=['POST'])
def playfair_decrypt():
    text, key = read_form("decrypt")
    matrix = playfair_cipher.create_playfair_matrix(key)
    result = playfair_cipher.playfair_decrypt(text, matrix)
    return show_result("decrypted text", text, key, result)


# TRANSPOSITION
@app.route("/transposition")
def transposition():
    return render_template('transposition.html')


@app.route("/transposition/encrypt", methods=['POST'])
def transposition_encrypt():
    text, key = read_form("encrypt")
    result = transposition_cipher.encrypt(text, int(key))
    return show_result("encrypted text", text, key, result)


@app.route("/transposition/decrypt", methods=['POST'])
def transposition_decrypt():
    text, key = read_form("decrypt")
    result = transposition_cipher.decrypt(text, int(key))
    return show_result("decrypted text", text, key, result)


# main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
