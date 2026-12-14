from PyQt5.QtWidgets import QWidget, QGridLayout, QApplication, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
import sys

class Centerlash(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PyQt")
        self.setWindowIcon(QIcon(r"C:\Users\ASUS\Pictures\icon2.jpg"))
        main_layout=QGridLayout()

        self.box1=QLabel("Box1")
        self.box2=QLabel("Box2")
        self.box3=QLabel("Box3")
        self.box4=QLabel("Box4")
        self.box5=QLabel("Box5")
        self.box6=QLabel("Box6")
        self.box7=QLabel("Box7")
        self.box8=QLabel("Box8")
        self.box9=QLabel("Box9")
        self.box10=QLabel("Box10")


        self.box1.setAlignment(Qt.AlignCenter)
        self.box2.setAlignment(Qt.AlignCenter)
        self.box3.setAlignment(Qt.AlignCenter)
        self.box4.setAlignment(Qt.AlignCenter)
        self.box5.setAlignment(Qt.AlignCenter)
        self.box6.setAlignment(Qt.AlignCenter)
        self.box7.setAlignment(Qt.AlignCenter)
        self.box8.setAlignment(Qt.AlignCenter)
        self.box9.setAlignment(Qt.AlignCenter)
        self.box10.setAlignment(Qt.AlignCenter)
        self.box1.setStyleSheet("border: 3px solid black;")

        self.box2.setStyleSheet("border: 3px solid black;")
        self.box3.setStyleSheet("border: 6px solid green")
        self.box4.setStyleSheet("border: 4px solid turquoise; color: red; font-size: 25px; font-weight: bold; font-style: italic")
        self.box5.setStyleSheet("border: 3px solid red;")
        self.box6.setStyleSheet("border: 6px  double blue")
        self.box7.setStyleSheet("border: 20px double black;")
        self.box8.setStyleSheet("border: 3px dashed Yellow;")
        self.box9.setStyleSheet("border: 10px dotted turquoise")
        self.box10.setStyleSheet("border: 3px dotted black;")

        main_layout.addWidget(self.box1, 0,0,1,2)
        main_layout.addWidget(self.box2, 0,2) #- rowSpan — pastga qarab qatorlarni egallaydi.
        #- columnSpan — yon tomonga ustunlarni egallaydi.
        # main_layout.addWidget(self.box3, 1,0)
        main_layout.addWidget(self.box4, 1,1)
        main_layout.addWidget(self.box5, 2,0)
        main_layout.addWidget(self.box6, 2,1,1,2)
        main_layout.addWidget(self.box7, 3,0)
        main_layout.addWidget(self.box8, 3,1)
        main_layout.addWidget(self.box9, 4,0,1,2)
        main_layout.addWidget(self.box10, 4,2)
        

        self.setLayout(main_layout)
app=QApplication(sys.argv)

window= Centerlash()
window.resize(450, 350)
window.show()

sys.exit(app.exec_())