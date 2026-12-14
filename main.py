import sys
from PyQt5.QtWidgets import QApplication
from register import Registratsiya

app = QApplication(sys.argv)
window = Registratsiya()
app.setStyle("Fusion")
window.show()
sys.exit(app.exec_())
