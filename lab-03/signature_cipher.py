import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.signature import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    """Bai tap mo rong Cau 02: ky so va xac minh chu ky RSA + ECC tren cung mot man hinh."""

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_rsa_gen_keys.clicked.connect(self.call_api_rsa_gen_keys)
        self.ui.btn_rsa_sign.clicked.connect(self.call_api_rsa_sign)
        self.ui.btn_rsa_verify.clicked.connect(self.call_api_rsa_verify)
        self.ui.btn_ecc_gen_keys.clicked.connect(self.call_api_ecc_gen_keys)
        self.ui.btn_ecc_sign.clicked.connect(self.call_api_ecc_sign)
        self.ui.btn_ecc_verify.clicked.connect(self.call_api_ecc_verify)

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

    def call_api_rsa_gen_keys(self):
        url = "http://127.0.0.1:5000/api/rsa/generate_keys"
        try:
            response = requests.get(url, timeout=120)
            if response.status_code == 200:
                self.show_info("RSA keys: " + response.json()["message"])
            else:
                print("Error while calling API")
                self.show_error(self.error_text(response))
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
            self.show_error("Cannot connect to the API server. Run api.py first.")

    def call_api_rsa_sign(self):
        url = "http://127.0.0.1:5000/api/rsa/sign"
        payload = {
            "message": self.ui.txt_info.toPlainText(),
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_rsa_sign.setText(data["signature"])
                self.ui.lbl_rsa_result.setText("RSA: signed")
                self.show_info("RSA Signed Successfully")
            else:
                print("Error while calling API")
                self.show_error(self.error_text(response))
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
            self.show_error("Cannot connect to the API server. Run api.py first.")

    def call_api_rsa_verify(self):
        url = "http://127.0.0.1:5000/api/rsa/verify"
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_rsa_sign.toPlainText()
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data["is_verified"]:
                    self.ui.lbl_rsa_result.setText("RSA: Verified Successfully")
                    self.show_info("RSA Verified Successfully")
                else:
                    self.ui.lbl_rsa_result.setText("RSA: Verified Fail")
                    self.show_info("RSA Verified Fail")
            else:
                print("Error while calling API")
                self.show_error(self.error_text(response))
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
            self.show_error("Cannot connect to the API server. Run api.py first.")

    def call_api_ecc_gen_keys(self):
        url = "http://127.0.0.1:5000/api/ecc/generate_keys"
        try:
            response = requests.get(url, timeout=120)
            if response.status_code == 200:
                self.show_info("ECC keys: " + response.json()["message"])
            else:
                print("Error while calling API")
                self.show_error(self.error_text(response))
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
            self.show_error("Cannot connect to the API server. Run api.py first.")

    def call_api_ecc_sign(self):
        url = "http://127.0.0.1:5000/api/ecc/sign"
        payload = {
            "message": self.ui.txt_info.toPlainText(),
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_ecc_sign.setText(data["signature"])
                self.ui.lbl_ecc_result.setText("ECC: signed")
                self.show_info("ECC Signed Successfully")
            else:
                print("Error while calling API")
                self.show_error(self.error_text(response))
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
            self.show_error("Cannot connect to the API server. Run api.py first.")

    def call_api_ecc_verify(self):
        url = "http://127.0.0.1:5000/api/ecc/verify"
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_ecc_sign.toPlainText()
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data["is_verified"]:
                    self.ui.lbl_ecc_result.setText("ECC: Verified Successfully")
                    self.show_info("ECC Verified Successfully")
                else:
                    self.ui.lbl_ecc_result.setText("ECC: Verified Fail")
                    self.show_info("ECC Verified Fail")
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
