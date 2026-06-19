from symtable import Class

from PySide6.QtWidgets import QMainWindow

Class servicioRestaurante (QMainWindow):
def __init__(self):
    super(servicioRestaurante,self).__init__()
    self.ui = Ui_MainWindow()
    self.ui.setupUi(self)
