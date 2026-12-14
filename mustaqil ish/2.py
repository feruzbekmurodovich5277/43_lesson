# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QTextEdit, QComboBox, QCheckBox
# from PyQt5.QtCore import Qt

# class InteractiveForm(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Interaktiv Form Misol")
#         self.setGeometry(100, 100, 500, 400)
#         self.initUI()

#     def initUI(self):
#         # ---------------- QLabel ----------------
#         self.label_title = QLabel("Foydalanuvchi Ma'lumotlari", self)
#         self.label_title.setGeometry(150, 10, 200, 30)
#         self.label_title.setAlignment(Qt.AlignCenter)

#         self.label_output = QLabel("", self)
#         self.label_output.setGeometry(50, 300, 400, 80)
#         self.label_output.setWordWrap(True)

#         # ---------------- QLineEdit ----------------
#         self.input_name = QLineEdit(self)
#         self.input_name.setGeometry(150, 50, 200, 30)
#         self.input_name.setPlaceholderText("Ismingizni kiriting")

#         # ---------------- QTextEdit ----------------
#         self.input_address = QTextEdit(self)
#         self.input_address.setGeometry(150, 90, 200, 60)
#         self.input_address.setPlaceholderText("Manzilingizni kiriting")

#         # ---------------- QComboBox ----------------
#         self.combo_country = QComboBox(self)
#         self.combo_country.setGeometry(150, 160, 200, 30)
#         self.combo_country.addItems(["O‘zbekiston", "Rossiya", "AQSh", "Qozog‘iston"])

#         # ---------------- QCheckBox ----------------
#         self.checkbox_agree = QCheckBox("Shartlarga roziman", self)
#         self.checkbox_agree.setGeometry(150, 200, 200, 30)

#         # ---------------- QPushButton ----------------
#         self.button_submit = QPushButton("Yuborish", self)
#         self.button_submit.setGeometry(150, 240, 100, 30)
#         self.button_submit.clicked.connect(self.submit_form)

#     # ---------------- Metodlar ----------------
#     def submit_form(self):
#         name = self.input_name.text()
#         address = self.input_address.toPlainText()
#         country = self.combo_country.currentText()
#         agree = self.checkbox_agree.isChecked()

#         if not name:
#             self.label_output.setText("Iltimos, ismingizni kiriting!")
#             return

#         if not agree:
#             self.label_output.setText("Siz shartlarga rozi emassiz!")
#             return

#         self.label_output.setText(
#             f"Ism: {name}\nManzil: {address}\nMamlakat: {country}\n✅ Form muvaffaqiyatli yuborildi!"
#         )

# # ---------------- Asosiy dastur ----------------
# app = QApplication([])
# window = InteractiveForm()
# window.show()
# app.exec()

# import sys
# from PyQt5.QtWidgets import (
#     QApplication, QWidget, QLabel, QLineEdit,
#     QComboBox, QCheckBox, QPushButton, QVBoxLayout,QTextEdit
# )

# class Forma(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Foydalanuvchi ma'lumotlari")
#         self.resize(350, 200)

#         layout = QVBoxLayout()

#         self.lbl_ism = QLabel("Ismingiz:")
#         self.inp_ism = QLineEdit()

#         self.lbl_shahar = QLabel("Shahar:")
#         self.cmb_shahar = QComboBox()
#         self.cmb_shahar.addItems(["Toshkent", "Samarqand", "Buxoro", "Andijon","Farg‘ona", "Namangan", "Xorazm"])


#         self.chk_shart = QCheckBox("Shartlarga roziman")

#         self.btn_saqlash = QPushButton("Saqlash")

#         self.lbl_izoh=QLabel("Izoh uchun:")

#         self.izoh=QTextEdit()

#         self.result=QLabel("")

#         layout.addWidget(self.lbl_ism)
#         layout.addWidget(self.inp_ism)
#         layout.addWidget(self.lbl_shahar)
#         layout.addWidget(self.cmb_shahar)
#         layout.addWidget(self.chk_shart)
#         layout.addWidget(self.btn_saqlash)
#         layout.addWidget(self.lbl_izoh)
#         layout.addWidget(self.izoh)
#         layout.addWidget(self.result)

#         self.btn_saqlash.clicked.connect(self.natija)

#         self.setLayout(layout)

#     def natija(self):
#         self.result.setText(f"Ism: {self.inp_ism.text()} \nShahar: {self.cmb_shahar.currentText()}")

# app = QApplication(sys.argv)
# f = Forma()
# f.show()
# sys.exit(app.exec_())

# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton

# class Oyna(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Signal va Slot")
#         self.resize(300, 150)

#         self.layout = QVBoxLayout()

#         self.inp = QLineEdit()
#         self.inp.setPlaceholderText("Matn kiriting...")

#         self.btn = QPushButton("Chiqarish")
#         self.lbl = QLabel("Natija bu yerda chiqadi")

#         self.layout.addWidget(self.inp)
#         self.layout.addWidget(self.btn)
#         self.layout.addWidget(self.lbl)

#         self.setLayout(self.layout)

#         self.btn.clicked.connect(self.chiqarish)

#     def chiqarish(self):
#         matn = self.inp.text()
#         if not matn:
#             self.lbl.setText("Iltimos, matn kiriting!")
#         else:
#             self.lbl.setText(f"Siz kiritdingiz: {matn}")

# app = QApplication(sys.argv)
# o = Oyna()
# o.show()
# sys.exit(app.exec_())

# import sys  # Python tizimi bilan bog‘liq modullarni import qilamiz
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

# class Example1(QWidget):  # QWidget dan meros olgan klass yaratamiz
#     def __init__(self):
#         super().__init__()  # QWidget konstruktorini chaqiramiz
#         self.setWindowTitle("Signal-Slot Misol 1")  # Oyna sarlavhasini belgilaymiz

#         self.label = QLabel("Salom!", self)  # QLabel yaratamiz va boshlang‘ich matn beramiz
#         self.button = QPushButton("Bos", self)  # QPushButton yaratamiz va matn beramiz

#         self.button.clicked.connect(self.change_text)
#         # QPushButton bosilganda signal emit qilinadi (clicked)
#         # Bu signal self.change_text() funksiyasiga ulanadi

#         layout = QVBoxLayout()  # Vertikal layout yaratamiz
#         layout.addWidget(self.label)  # Layoutga QLabel qo‘shamiz
#         layout.addWidget(self.button)  # Layoutga QPushButton qo‘shamiz
#         self.setLayout(layout)  # Layoutni oynaga o‘rnatamiz

#     def change_text(self):  # Signal chaqirgan slot funksiyasi
#         self.label.setText("Button bosildi!")  # QLabel matnini o‘zgartiramiz

# app = QApplication(sys.argv)  # QApplication yaratamiz (barcha PyQt ilovalari uchun kerak)
# window = Example1()  # Example1 oynasini yaratamiz
# window.show()  # Oynani ekranga chiqaramiz
# sys.exit(app.exec_())  # Ilova ishlashini boshlaymiz va tugag

# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QVBoxLayout

# class Example2(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Signal-Slot Misol 2")

#         self.label = QLabel("Bu yerda yozuv ko‘rinadi", self)  # QLabel yaratamiz
#         self.line_edit = QLineEdit(self)  # QLineEdit yaratamiz (matn kiritish uchun)

#         self.line_edit.textChanged.connect(self.update_label)
#         # textChanged signali har safar matn o‘zgarganda emit qilinadi
#         # update_label funksiyasiga ulanadi

#         layout = QVBoxLayout()
#         layout.addWidget(self.line_edit)
#         layout.addWidget(self.label)
#         self.setLayout(layout)

#     def update_label(self, text):  # Slot funksiyasi, text parametri QLineEdit matni
#         self.label.setText(text)  # QLabel matnini QLineEdit dagi matn bilan yangilaymiz

# app = QApplication(sys.argv)
# window = Example2()
# window.show()
# sys.exit(app.exec_())

# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QCheckBox, QVBoxLayout

# class Example3(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Signal-Slot Misol 3")

#         self.label = QLabel("Checkbox holati: False", self)  # QLabel yaratamiz
#         self.checkbox = QCheckBox("Belgilash", self)  # QCheckBox yaratamiz

#         self.checkbox.stateChanged.connect(self.update_label)
#         # stateChanged signali checkbox holati o‘zgarganda chaqiriladi
#         # update_label funksiyasiga ulanadi

#         layout = QVBoxLayout()
#         layout.addWidget(self.checkbox)
#         layout.addWidget(self.label)
#         self.setLayout(layout)

#     def update_label(self, state):  # Slot funksiyasi, state parametri 0 yoki 2 (unchecked/checked)
#         self.label.setText(f"Checkbox holati: {bool(state)}")
#         # holatni bool ga aylantirib QLabelga yozamiz

# app = QApplication(sys.argv)
# window = Example3()
# window.show()
# sys.exit(app.exec_())




# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QComboBox, QVBoxLayout

# class Example4(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Signal-Slot Misol 4")

#         self.label = QLabel("Tanlov qilinmadi", self)  # QLabel yaratamiz
#         self.combo = QComboBox(self)  # QComboBox yaratamiz
#         self.combo.addItems(["Olma", "Banan", "Apelsin"])  # Tanlov elementlarini qo‘shamiz

#         self.combo.currentTextChanged.connect(self.update_label)
#         # currentTextChanged signali combo box tanlovi o‘zgarganda emit qilinadi
#         # update_label funksiyasiga ulanadi

#         layout = QVBoxLayout()
#         layout.addWidget(self.combo)
#         layout.addWidget(self.label)
#         self.setLayout(layout)

#     def update_label(self, text):  # Slot funksiyasi, text parametri tanlangan element
#         self.label.setText(f"Siz tanladingiz: {text}")  # QLabel matnini yangilaymiz

# app = QApplication(sys.argv)
# window = Example4()
# window.show()
# sys.exit(app.exec_())

# from PyQt5.QtWidgets import QApplication,QWidget, QLineEdit, QLabel,QPushButton,QVBoxLayout, QHBoxLayout

# import sys

# class Mustaqil(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Signal va slot")
#         self.setGeometry(200,200, 400, 350)

#         self.line_edit=QLineEdit()
#         self.line_edit.textChanged.connect(self.line_changed)

#         self.btn=QPushButton("Tozalash",self)
#         self.btn.clicked.connect(self.line_clear)

#         self.btn1=QPushButton("To upper")
#         self.btn1.clicked.connect(self.upper)
#         self.label=QLabel("Natija shu yerda chiqadi")

#         self.second_row=QHBoxLayout()
#         self.second_row.addWidget(self.btn1)
#         self.second_row.addWidget(self.btn)

#         self.main_layout=QVBoxLayout()
#         self.main_layout.addWidget(self.line_edit)
#         self.main_layout.addLayout(self.second_row)
#         self.main_layout.addWidget(self.label)

#         self.setLayout(self.main_layout)

#     def line_clear(self):
#         self.line_edit.clear()
#     def upper(self):
#         text=self.line_edit.text()
#         self.label.setText(text.upper())
#     def line_changed(self,text):
#         self.label.setText(text)
# app=QApplication(sys.argv)
# window=Mustaqil()

# window.show()
# sys.exit(app.exec_())

# import sys
# from PyQt5.QtWidgets import QMainWindow, QApplication, QAction, QMessageBox

# from PyQt5.QtCore import Qt

# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Menyu va Toolbar misol")
#         self.resize(400, 300)

#         self.statusBar().showMessage("Tayyor", 3000)

#         self.yarat_menyular()
#         self.yarat_toolbar()

#     def yarat_menyular(self):
#         menubar = self.menuBar()

#         fayl_menyu = menubar.addMenu("Fayl")
#         yordam_menyu = menubar.addMenu("Yordam")

#         chiqish_action = QAction("Chiqish", self)
#         chiqish_action.triggered.connect(self.close)

#         haq_action = QAction("Dastur haqida", self)
#         haq_action.triggered.connect(self.dastur_haqida)

#         yangi = QAction("Yangi", self)
#         yangi.triggered.connect(self.func_yangi)

#         saqlash = QAction("Saqlash", self)
#         saqlash.triggered.connect(self.func_saqlash)

#         fayl_menyu.addAction(chiqish_action)
#         fayl_menyu.addAction(yangi)
#         fayl_menyu.addAction(saqlash)
#         yordam_menyu.addAction(haq_action)

#     def yarat_toolbar(self):
#         toolbar = self.addToolBar("Asosiy")

#         self.addToolBar(Qt.LeftToolBarArea, toolbar)

#         salom_action = QAction("Salom", self)
#         salom_action.triggered.connect(self.salom_de)

#         chiqish=QAction("Chiqish", self)
#         chiqish.triggered.connect(self.close)

#         toolbar.addAction(salom_action)
#         toolbar.addAction(chiqish)
#         toolbar.addAction(salom_action)

#     def dastur_haqida(self):
#         QMessageBox.information(self, "Dastur haqida", "Bu PyQt5 o'rgatish uchun misol dastur.")

#     def func_saqlash(self):
#         QMessageBox.information(self, "Saqlash", "Bu yerda Saqlash funksiyasi bolishi kerak!")

#     def func_yangi(self):
#         QMessageBox.information(self, "Yangi", "Bu yerda yangi actioni bajaradigan funk bolishi kerak.")



#     def salom_de(self):
#         QMessageBox.information(self, "Salom", "Assalomu alaykum!")
#         self.statusBar().showMessage("Assalomu alaykum!")

# app = QApplication(sys.argv)
# w = MainWindow()
# w.show()
# sys.exit(app.exec_())

# from PyQt5.QtWidgets import QApplication, QWidget, QMessageBox
# import sys

# class QuestionDemo(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Question Example")
#         self.ask_question()

#     def ask_question(self):
#         # Savol xabari va foydalanuvchi javobi
#         reply = QMessageBox.question(
#             self,
#             "Savol",
#             "Dasturdan chiqmoqchimisiz?",
#             QMessageBox.Yes | QMessageBox.No,
#             QMessageBox.Yes
#         )

#         if reply == QMessageBox.Yes:
#             print("Foydalanuvchi 'Yes' tugmasini bosdi")
#         else:
#             print("Foydalanuvchi 'No' tugmasini bosdi")

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     demo = QuestionDemo()
#     demo.show()
#     sys.exit(app.exec_())
# import sys
# from PyQt5.QtWidgets import (
#     QApplication, QWidget, QVBoxLayout, QPushButton,
#     QTextEdit, QFileDialog, QMessageBox
# )

# class FaylOquvchi(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Fayl o'quvchi")
#         self.resize(400, 300)

#         self.layout = QVBoxLayout()
#         self.btn_och = QPushButton("Fayl tanlash")
#         self.text = QTextEdit()

#         self.layout.addWidget(self.btn_och)
#         self.layout.addWidget(self.text)
#         self.setLayout(self.layout)

#         self.btn_och.clicked.connect(self.fayl_tanlash)

#     def fayl_tanlash(self):
#         fayl_nomi, _ = QFileDialog.getOpenFileName(self, "Fayl tanlang", "", "Matn fayllar (*.txt);;Barcha fayllar (*.*)")
#         if fayl_nomi:
#             try:
#                 with open(fayl_nomi, "r", encoding="utf-8") as f:
#                     mazmun = f.read()
#                 self.text.setPlainText(mazmun)
#             except Exception as e:
#                 QMessageBox.critical(self, "Xatolik", f"Faylni o'qishda xatolik: {e}")

# app = QApplication(sys.argv)
# o = FaylOquvchi()
# o.show()
# sys.exit(app.exec_())

# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QTableWidget, QTableWidgetItem, QVBoxLayout

# class JadvalOyna(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Talabalar jadvali")
#         self.resize(400, 250)

#         layout = QVBoxLayout()
#         self.table = QTableWidget()
#         self.table.setRowCount(3)
#         self.table.setColumnCount(3)
#         self.table.setHorizontalHeaderLabels(["Ism", "Yosh", "Bahosi"])

#         ma_lar = [
#             ("Ali", "20", "85"),
#             ("Vali", "19", "90"),
#             ("Laylo", "21", "95"),
#         ]

#         for qator, (ism, yosh, baho) in enumerate(ma_lar):
#             self.table.setItem(qator, 0, QTableWidgetItem(ism))
#             self.table.setItem(qator, 1, QTableWidgetItem(yosh))
#             self.table.setItem(qator, 2, QTableWidgetItem(baho))

#         layout.addWidget(self.table)
#         self.setLayout(layout)

# app = QApplication(sys.argv)
# o = JadvalOyna()
# o.show()
# sys.exit(app.exec_())

# from PyQt5.QtWidgets import QApplication, QTreeWidget, QTreeWidgetItem, QWidget, QVBoxLayout
# import sys

# class MyTreeApp(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("QTreeWidget Misol")
#         self.setGeometry(100, 100, 500, 300)
#         self.layout = QVBoxLayout()

#         # QTreeWidget yaratish
#         self.tree = QTreeWidget()
#         self.tree.setColumnCount(2)  # 2 ustunli daraxt
#         self.tree.setHeaderLabels(["Ism", "Yosh","Fakultet", "Guruh"])  # ustun sarlavhalari

#         # Top level element qo‘shish
#         parent1 = QTreeWidgetItem(["Aziz", "25", "Matematika", "402"])
#         parent2 = QTreeWidgetItem(["Shahlo", "30", "Adabiyot", "58"])
#         self.tree.addTopLevelItem(parent1)
#         self.tree.addTopLevelItem(parent2)

#         # Child element qo‘shish
#         child1 = QTreeWidgetItem(["Ali", "5", "fizbos", "42"])
#         child2 = QTreeWidgetItem(["Vali", "7","Sport", "402"])
#         parent1.addChild(child1)
#         parent1.addChild(child2)

#         # Signal-slot misol
#         self.tree.itemClicked.connect(self.on_item_click)

#         self.layout.addWidget(self.tree)
#         self.setLayout(self.layout)

#     def on_item_click(self, item, column):
#         print(f"Tanlangan element: {item.text(0)}, Ustun: {column}")

# app = QApplication(sys.argv)
# window = MyTreeApp()
# window.show()
# sys.exit(app.exec_())

# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
# from PyQt5.QtCore import QTimer, QTime, Qt


# class SoatOyna(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Raqamli soat")
#         self.resize(400, 300)

#         self.layout = QVBoxLayout()
#         self.lbl = QLabel()
#         self.lbl.setStyleSheet("font-size: 50px; font-style: bold; color: turquoise")
#         self.lbl.setAlignment(Qt.AlignCenter)
#         self.layout.addWidget(self.lbl)
#         self.setLayout(self.layout)

#         self.timer = QTimer()
#         self.timer.timeout.connect(self.yangilash)
#         self.timer.start(1000)

#         self.yangilash()

#     def yangilash(self):
#         hozir = QTime.currentTime().toString("HH:mm:ss")
#         self.lbl.setText(f"Hozirgi vaqt: {hozir}")

# app = QApplication(sys.argv)
# o = SoatOyna()
# o.show()
# sys.exit(app.exec_())

# import sys, time
# from PyQt5.QtCore import QThread, pyqtSignal
# from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel

# class IshchiThread(QThread):
#     natija_signal = pyqtSignal(int)

#     def run(self):
#         jami = 0
#         for i in range(1, 6):
#             time.sleep(1)  # Og'ir ish sifatida tasavvur qilamiz
#             jami += i
#             self.natija_signal.emit(jami)

# class Oyna(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("QThread misol")
#         self.resize(300, 150)

#         self.layout = QVBoxLayout()
#         self.btn_boshlash = QPushButton("Hisoblashni boshlash")
#         self.lbl = QLabel("Natija: -")

#         self.layout.addWidget(self.btn_boshlash)
#         self.layout.addWidget(self.lbl)
#         self.setLayout(self.layout)

#         self.btn_boshlash.clicked.connect(self.boshlash)

#     def boshlash(self):
#         self.thread = IshchiThread()
#         self.thread.natija_signal.connect(self.yangilash)
#         self.thread.start()

#     def yangilash(self, qiymat):
#         self.lbl.setText(f"Natija: {qiymat}")

# app = QApplication(sys.argv)
# o = Oyna()
# o.show()
# sys.exit(app.exec_())

# import sys
# import mysql.connector
# from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QMessageBox

# class MySQLDemo(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("MySQL demo")
#         self.resize(500, 300)

#         self.layout = QVBoxLayout()
#         self.btn_yukla = QPushButton("Ma'lumotlarni yuklash")
#         self.table = QTableWidget()

#         self.layout.addWidget(self.btn_yukla)
#         self.layout.addWidget(self.table)
#         self.setLayout(self.layout)

#         self.btn_yukla.clicked.connect(self.yuklash)

#     def db_ulan(self):
#         conn = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="parol",
#             database="test_db"
#         )
#         return conn

#     def yuklash(self):
#         try:
#             conn = self.db_ulan()
#             cursor = conn.cursor()
#             cursor.execute("SELECT id, ism, yosh FROM talabalar")
#             rows = cursor.fetchall()

#             self.table.setRowCount(len(rows))
#             self.table.setColumnCount(3)
#             self.table.setHorizontalHeaderLabels(["ID", "Ism", "Yosh"])

#             for r, row in enumerate(rows):
#                 for c, val in enumerate(row):
#                     self.table.setItem(r, c, QTableWidgetItem(str(val)))

#             cursor.close()
#             conn.close()
#         except Exception as e:
#             QMessageBox.critical(self, "Xatolik", f"Ma'lumot yuklashda xatolik: {e}")

# app = QApplication(sys.argv)
# o = MySQLDemo()
# o.show()
# sys.exit(app.exec_())

# from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QPushButton
# import database

# class MainWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Kitoblar")
#         self.resize(500, 300)

#         self.layout = QVBoxLayout()
#         self.btn_yukla = QPushButton("Kitoblarni yuklash")
#         self.table = QTableWidget()

#         self.layout.addWidget(self.btn_yukla)
#         self.layout.addWidget(self.table)
#         self.setLayout(self.layout)

#         self.btn_yukla.clicked.connect(self.yuklash)

#     def yuklash(self):
#         rows = database.get_all_books()
#         self.table.setRowCount(len(rows))
#         self.table.setColumnCount(3)
#         self.table.setHorizontalHeaderLabels(["ID", "Nomi", "Muallif"])

#         for r, row in enumerate(rows):
#             for c, val in enumerate(row):
#                 self.table.setItem(r, c, QTableWidgetItem(str(val)))