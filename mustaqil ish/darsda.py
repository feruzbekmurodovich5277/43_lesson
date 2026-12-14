from PyQt5.QtWidgets import QMessageBox, QApplication, QWidget, QPushButton, QFormLayout
from PyQt5.QtGui import QIcon

import sys

app = QApplication(sys.argv)

window = QWidget()
window.resize(400,300)
layout = QFormLayout()
window.setWindowIcon(QIcon(r"C:\Users\ASUS\Pictures\untitledq.png"))

def ochir():
    javob = QMessageBox.question(
        window,
        "Tasdiqlash",
        "Haqiqatdan ham o'chirmoqchimisiz?",
        QMessageBox.Yes | QMessageBox.No,
    )

    if javob == QMessageBox.Yes:
        print("Ha, davom etamiz!")
    else:
        print("Yo'q , bekor qilindi!")

window.setWindowTitle("Sorovnoma")
btn = QPushButton("O'chirish")
layout.addWidget(btn)
btn.clicked.connect(ochir)
def bos():
    QMessageBox.critical(window, "Xatolik", "Faylni ochishda xatolik!")
btn1=QPushButton("Bos")
layout.addWidget(btn1)
btn1.clicked.connect(bos)
window.setLayout(layout)
window.show()

sys.exit(app.exec_())
