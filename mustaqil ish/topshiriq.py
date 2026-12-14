import sys 
from PyQt5.QtWidgets import QApplication, QLabel, QPushButton, QWidget,QLineEdit,QFormLayout, QMessageBox
import json
class Ekran(QWidget):
    def __init__(self):
        super().__init__()

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Yangi qurilma qo'shish ilovasi")
        self.resize(500, 200)
        self.qurilma = QLineEdit(self)
        self.brend = QLineEdit(self)
        self.narxi = QLineEdit(self)
        self.tur = QLineEdit(self)

        self.saqlash_btn = QPushButton("Qo'shish")
        self.saqlash_btn.clicked.connect(self.saqlash)


        layout = QFormLayout()
        layout.addRow("Qurilma nomi: ", self.qurilma)
        layout.addRow("Brend:", self.brend)
        layout.addRow("Narxi:", self.narxi)
        layout.addRow("Turi:", self.tur)
        layout.addRow(self.saqlash_btn)
        
        self.setLayout(layout)
    def saqlash(self):
        if len(self.qurilma.text())==0:
            QMessageBox.warning(self, "Error", "Qurilma nomini kiriting!")
            return None
        if len(self.brend.text())==0:
            QMessageBox.warning(self, "Error", "Brendni kiriting!")
            return None
        if len(self.narxi.text())==0 and (type(self.narxi.text())==int or type(self.narxi.text())==float):
            QMessageBox.warning(self, "Error", "Narxini kiriting!")
            return None
        if len(self.tur.text())==0:
            QMessageBox.warning(self, "Error", "Turini kiriting!")
            return None

        product= {
            "name": self.qurilma.text(),
            "brand": self.brend.text(),
            "price": float(self.narxi.text()),
            "type": self.tur.text()
        }

        try:
            with open("products.json", "r", encoding="utf-8") as file:
                maxsulotlar=json.load(file)
        except: 
            maxsulotlar= []
        with open("products.json", "w", encoding="utf-8") as f:
            maxsulotlar.append(product)
            json.dump(maxsulotlar,f, indent=4)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    oyna = Ekran()
    oyna.show()
    sys.exit(app.exec_())