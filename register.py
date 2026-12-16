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
            " font-size: 25px; color: #8B5CF6; border: 8px solid blue; font-weight: bold; border-radius: 25px; padding: 8px;",
        )
        self.label.setAlignment(Qt.AlignCenter)
        self.username = QLineEdit()
        self.username.setPlaceholderText("Foydalanuvchin nomi")
        self.email = QLineEdit()
        self.email.setPlaceholderText("example@gmail.com")
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("+998 90 123 45 67")
        self.phone.setText("+998")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Parolingiz")
        self.password.setEchoMode(QLineEdit.Password)
        self.show_password = QCheckBox("🔐Ko'rsatish")

        self.button = QPushButton("Ro'yxatdan o'tish")
        self.button.setStyleSheet("background-color: #2563EB; color: white; padding: 10px 25px; border: none; border-radius: 25px; font-size: 15px; font-weight: bold")
        self.button.clicked.connect(self.royxatdan_otish)
        self.btnEnter = QPushButton("Hisobingiz bormi?  ➡️Kirish")
        self.btnEnter.setStyleSheet("color: blue; padding: 10px 25px; font-size: 15px")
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
        ism = self.username.text().strip()
        email = self.email.text().strip()
        telephone = self.phone.text().strip()
        passw = self.password.text().strip()

        if not ism:
            QMessageBox.critical(self, "Xatolik", "Name kiriting!")
            return
        elif not all(harf.isalpha() or harf==" " for harf in ism):
            QMessageBox.critical(self, "Xatolik", "Ism faqat harflardan iborat bo'lishi kerak!")
            return
        if not email:
            QMessageBox.critical(self, "Xatolik", "Emailingizni kiriting!")
            return
        elif email.count("@")!=1 or "." not in email.split("@")[1] or " " in email:
            QMessageBox.critical(self,"Validation Error", "Email formati noto'gri!")
            return
        if telephone =="":
            QMessageBox.critical(self, "Xatolik!", "Telefone raqamingizni kiritng!")
            return
        elif not telephone.startswith("+") or not telephone[1:].isdigit():
            QMessageBox.critical(self, "Validation Error", "Error in phone number's format ")
            return
        if passw =="":
            QMessageBox.critical(self, "Passwordda xatolik!", "Passwordni kiriting!")
            return
        try:
            with open("users.json", "r", encoding="utf-8") as file:
                baza = json.load(file)
        except FileNotFoundError:
            baza = {"users": []}
       
        for user in baza["users"]:
            if ism==user["username"]:
                QMessageBox.warning(self,"Xatolik", "Bu username band!")
                return
            if email==user["email"]:
                QMessageBox.warning(self, "Xatolik!", "Bu email band!")
                return


        baza["users"].append({"username": ism,
            "email": email,
            "phone": telephone,
            "password": passw})
        with open("users.json", "w", encoding="utf-8") as fayl:
            json.dump(baza, fayl,indent=4)
            QMessageBox.information(self, "Information", "Ro'yxatga muvaffaqiyatli qo'shildi!")
            from home import Home
            self.home_window=Home()
            self.home_window.show()
            self.close()
    
    def kirish(self):
        from login import Login

        self.login_window=Login()
        self.login_window.show()
        self.close()

