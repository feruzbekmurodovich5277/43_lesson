import qtawesome as qta
from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QPushButton,
    QApplication,
    QLabel,QLineEdit,QCheckBox
)
from PyQt5.QtGui import QIcon
import sys


class Sozlama(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sozlamalar")
        self.setWindowIcon(QIcon(r"C:\Users\ASUS\Pictures\iconSozlama.png"))
        self.setGeometry(200, 200, 400, 300)

        self.layout=QFormLayout()

        self.name=QLineEdit()
        self.name.setPlaceholderText("Ismingizni kiriting...")
        
        self.parol=QLineEdit()
        self.parol.setPlaceholderText("Parolni kiriting...")
        self.parol.setEchoMode(QLineEdit.Password)

        self.show_parol=QCheckBox("Parolni ko'rsatish")
        self.show_parol.clicked.connect(self.password_changed)
        
       

        self.notification=QCheckBox("Bildirishnomalarni yoqish")

        self.rozilik=QCheckBox("Shartlarga roziman")

        self.saqlash=QPushButton("Saqlash")

        self.saqlash.clicked.connect(self.show_natija)

        self.natija=QLabel()

        self.layout.addRow("Ismingiz: ", self.name)
        self.layout.addRow("Parol: ",self.parol)
        self.layout.addRow(self.show_parol)
        self.layout.addRow(self.notification)
        self.layout.addRow(self.rozilik)
        self.layout.addRow(self.saqlash)
        self.layout.addRow(self.natija)

        self.setLayout(self.layout)

    def show_natija(self):
        self.natija.setText(f"Natija:\nIsm:{self.name.text()}\nParol:{self.parol.text()}\nBildirishnomalar:{"Yoqilgan" if self.notification.isChecked() else "Yoqilmagan"}\nRozilik:{"Berilgan" if self.rozilik.isChecked() else "Berilmagan"}")
    def password_changed(self,checked):
        if checked:
            self.parol.setEchoMode(QLineEdit.Normal)
        else:
            self.parol.setEchoMode(QLineEdit.Password)

if __name__=="__main__":
    app=QApplication(sys.argv)
    app.setStyle("Fusion")
    window=Sozlama()
    window.show()
    sys.exit(app.exec_())


       


# app = QApplication(sys.argv)

# window = Sozlama()
# window.show()
# sys.exit(app.exec_())
