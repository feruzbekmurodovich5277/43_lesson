from PyQt5.QtWidgets import (
    QWidget,
    QComboBox,
    QPushButton,
    QApplication,
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QMessageBox,
)
import sys


class Convertation(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Combo Box")
        self.setGeometry(200, 200, 400, 300)
        layout = QVBoxLayout()

        self.box = QComboBox()
        self.box.addItem("EUR", 11000.0)
        self.box.addItem("USD", 12000.0)
        self.box.addItem("RUB", 5000.0)
        self.box.setCurrentIndex(1)

        self.summa = QLineEdit()
        self.summa.setPlaceholderText("Summani kiriting: ")
        self.miqdor = (
            self.summa.text().replace(",", ".")
            if "," in self.summa.text()
            else self.summa.text()
        )

        self.btn = QPushButton("Convert")
       
        self.box.currentTextChanged.connect(self.valyuta_changed)
        self.btn.clicked.connect(self.convert)
        self.label = QLabel("")
        self.label_son = QLabel(f"Valyutalar soni: {self.box.count()} ta")

        layout.addWidget(self.box)
        layout.addWidget(self.summa)
        layout.addWidget(self.label_son)
        layout.addWidget(self.btn)
        layout.addWidget(self.label)

        self.setLayout(layout)

    def valyuta_changed(self):
        self.label.setText(f"{self.box.currentText()}")

    def convert(self):
        try:

            miqdor = float(self.summa.text().replace(",", "."))
            result = miqdor / self.box.currentData()
            self.label.setText(
                f"{miqdor} so'm = {round(result, 2)} {self.box.currentText()}"
            )
        except ValueError:
            QMessageBox.warning(self, "Ogohlantirish", "Summa xato kiritildi!")
            return


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Convertation()
    window.show()
    sys.exit(app.exec_())
