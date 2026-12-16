
from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon


class Home(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Home")
        self.setWindowIcon(QIcon(r"C:\Users\ASUS\Pictures\icon3.jpg"))
        self.setGeometry(400, 200, 500, 300)

        layout = QVBoxLayout()
        # sidebar =QWidget()
        # self.setFixedWidth(250)
        # sidebar.setStyleSheet("backgroud-color: #292477;")

        # sidebar_layout=QVBoxLayout()

        

        self.label = QLabel("Welcome to Home Page!")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("""
            font-size: 28px;
            color: #8B5CF6;
            font-weight: bold;
        """)

        self.btn_exit = QPushButton("Chiqish")
        self.btn_exit.setStyleSheet("""
            background-color: #2563EB;
            color: white;
            padding: 10px;
            font-size: 16px;
        """)

        self.btn_exit.clicked.connect(self.close)

        layout.addWidget(self.label)
        layout.addWidget(self.btn_exit)

        self.setLayout(layout)
  