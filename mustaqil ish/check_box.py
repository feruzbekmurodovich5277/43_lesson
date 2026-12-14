import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QLineEdit, QCheckBox, QPushButton,
    QLabel, QMessageBox
)

class Register(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ro'yxatdan o'tish")
        self.resize(350, 250)

        self.password = QLineEdit()
        self.password.setPlaceholderText("Parolni kiriting")
        self.password.setEchoMode(QLineEdit.Password)

        self.show_password = QCheckBox("Parolni ko'rsatish")
        self.agree = QCheckBox("Shartlarga roziman")

        self.btn = QPushButton("Ro'yxatdan o'tish")
        self.label = QLabel()

        layout = QVBoxLayout()
        layout.addWidget(self.password)
        layout.addWidget(self.show_password)
        layout.addWidget(self.agree)
        layout.addWidget(self.btn)
        layout.addWidget(self.label)

        self.setLayout(layout)

        self.show_password.toggled.connect(self.password_changed)
        self.btn.clicked.connect(self.register)

    def password_changed(self, checked):
        if checked:
            self.password.setEchoMode(QLineEdit.Normal)
        else:
            self.password.setEchoMode(QLineEdit.Password)

    def register(self):
        if self.agree.isChecked():
            QMessageBox.information(
                self,
                "Muvaffaqiyatli",
                "Ro'yxatdan o'tish amalga oshirildi!"
            )
        else:
            QMessageBox.warning(
                self,
                "Ogohlantirish",
                "Avval shartlarga rozilik bildiring!"
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Register()
    window.show()
    sys.exit(app.exec_())