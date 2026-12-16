import json
from register import Registratsiya
from home import Home
from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QCheckBox,
    QHBoxLayout,
    QPushButton,
    QFormLayout,
    QLineEdit,
    QApplication,
    QVBoxLayout,
    QMessageBox,
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
import sys


class Login(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.setWindowIcon(QIcon(r"C:\Users\ASUS\Pictures\icon3.jpg"))
        self.setGeometry(600, 200, 600, 300)
        layout = QFormLayout()

        self.label = QLabel("Welcome Back!")
        self.label.setStyleSheet(
            " font-size: 30px; color: #8B5CF6; border: 8px solid blue;  font-weight:bold; border-radius: 25px; padding: 10px 25px",
        )
        self.label.setAlignment(Qt.AlignCenter)
        self.label1=QLabel("Tizimga kirish uchun ma'lumotlaringizni kiriting")
        self.label1.setStyleSheet("padding: 10px 40px; color: black;")
        self.label1.setAlignment(Qt.AlignCenter)
        self.username = QLineEdit()
        self.username.setPlaceholderText("Username yoki Email kiriting...")

      

        self.password = QLineEdit()
        self.password.setPlaceholderText("Parolingizni kiriting...")
        self.password.setEchoMode(QLineEdit.Password)
        self.show_password = QCheckBox("🔐Parolni ko'rsatish")

        self.button = QPushButton("➡️Kirish")
        self.button.setStyleSheet("background-color: #2563EB; color: white; border-radius:15px; padding:10px 25px; font-size: 15px;")
        self.button.clicked.connect(self.kirish)
        self.btnEnter = QPushButton("👤+ Ro'yxatdan o'tish")
        self.btnEnter.clicked.connect(self.royxatdan_otish)
        self.btnEnter.setStyleSheet("color: blue;padding: 10px; font-size: 15px;")
     

        layout.addRow(self.label)
        layout.addRow(self.label1)
        layout.addRow("👤Username yoki Email: ", self.username)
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

    def kirish(self):
        ism = self.username.text().strip()
        passw = self.password.text().strip()

        if ism =="":
            QMessageBox.critical(self, "Xatolik", "Username yoki Email kiriting!")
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
            if (ism==user["username"] or ism==user["email"]) and passw==user["password"] :
                QMessageBox.information(self,"Info!", "Muvaffaqiyatli kirdingiz!")  
                self.home_window = Home()
                self.home_window.show()
                self.close()
                return             
        QMessageBox.warning(self,"Ogohlantirish!", "Bu username / email yoki parol noto'g'ri!")


    def royxatdan_otish(self):
        self.registr_window=Registratsiya()
        self.registr_window.show()
        self.close()



