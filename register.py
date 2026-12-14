import json

from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QCheckBox,
    QHBoxLayout,
    QPushButton,
    QFormLayout,
    QLineEdit,
   
    QVBoxLayout,
    QMessageBox,
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
import sys


class Registratsiya(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Register")
        self.setWindowIcon(QIcon(r"C:\Users\ASUS\Pictures\icon3.jpg"))
        self.setGeometry(200, 200, 600, 300)
        layout = QFormLayout()

        self.label = QLabel("Create a Free Account")
        self.label.setStyleSheet(
            " font-size: 30px; color: #8B5CF6; border: 6px solid blue; ",
        )
        self.label.setAlignment(Qt.AlignCenter)
        self.username = QLineEdit()
        self.username.setPlaceholderText("Foydalanuvchin nomi")
        self.email = QLineEdit()
        self.email.setPlaceholderText("example@gmail.com")
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("+998 90 123 45 67")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Parolingiz")
        self.password.setEchoMode(QLineEdit.Password)
        self.show_password = QCheckBox("🔐Ko'rsatish")

        self.button = QPushButton("Ro'yxatdan o'tish")
        self.button.setStyleSheet("background-color: #2563EB; color: white;")
        self.button.clicked.connect(self.royxatdan_otish)
        self.btnEnter = QPushButton("Hisobingiz bormi? Kirish")
        self.btnEnter.clicked.connect(self.kirish) 

        layout.addRow(self.label)
        layout.addRow("👤Username: ", self.username)
        layout.addRow("📧Email: ", self.email)
        layout.addRow("📞Phone: ", self.phone)
        layout.addRow("🔑Password", self.password)
        layout.addWidget(self.show_password)
        layout.addRow(self.button)
        layout.addRow(self.btnEnter)

        self.setLayout(layout)
        self.show_password.clicked.connect(self.show_pass)

    def show_pass(self, checked):
        if checked:
            self.password.setEchoMode(QLineEdit.Normal)
        else:
            self.password.setEchoMode(QLineEdit.Password)

    def royxatdan_otish(self):
        ism = self.username.text()
        email = self.email.text()
        telephone = self.phone.text()
        passw = self.password.text()

        if ism =="":
            QMessageBox.critical(self, "Xatolik", "Name kiriting!")
            return
        if email == "":
            QMessageBox.critical(self, "Xatolik", "Emailingizni kiriting!")
            return
        if telephone =="":
            QMessageBox.critical(self, "Xatolik!", "Telefone raqamingizni kiritng!")
            return
        if passw =="":
            QMessageBox.critical(self, "Passwordda xatolik!", "Passwordni kiriting!")
            return
        try:
            with open("users.json", "r", encoding="utf-8") as file:
                baza = json.load(file)
        except:
            baza = {"users": []}
       
        for user in baza["users"]:
            if ism==user["username"]:
                QMessageBox.warning(self,"Xatolik", "Bu username band!")
            if email==user["email"]:
                QMessageBox.warning(self, "Xatolik!", "Bu email band!")


            baza["users"].append({"username": ism,
            "email": email,
            "phone": telephone,
            "password": passw})
            with open("users.json", "w", encoding="utf-8") as fayl:
                json.dump(baza, fayl,indent=4)
            QMessageBox.information(self, "Information", "Ro'yxatga muvaffaqiyatli qo'shildi!")
    
    def kirish(self):
        from login import Login

        self.login_window=Login()
        self.login_window.show()
        self.close()

