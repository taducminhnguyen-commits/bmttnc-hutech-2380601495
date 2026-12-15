import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.transposition import Ui_MainWindow
import requests

API = "http://127.0.0.1:5000/api/transposition"


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def show_info(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()

    def show_error(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Warning)
        msg.setText(text)
        msg.exec_()

    def error_text(self, response):
        try:
            return response.json().get("error", "Error while calling API")
        except ValueError:
            return "Error while calling API"

    def call_api_encrypt(self):
        url = API + "/encrypt"
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["encrypted_message"])
                self.show_info("Encrypted Successfully")
            else:
                print("Error while calling API")
                self.show_error(self.error_text(response))
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
            self.show_error("Cannot connect to the API server. Run api.py first.")

    def call_api_decrypt(self):
        url = API + "/decrypt"
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plain_text.setText(data["decrypted_message"])
                self.show_info("Decrypted Successfully")
            else:
                print("Error while calling API")
                self.show_error(self.error_text(response))
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
            self.show_error("Cannot connect to the API server. Run api.py first.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
