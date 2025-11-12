from PyQt5.QtWidgets import QApplication, QWidget, QPushButton
from PyQt5.Qt import Qt
from PyQt5.QtCore import pyqtSlot
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtPrintSupport import *
import os, sys

from cadastro import Ui_Cadastrar
from mainwindow import Ui_MainWindow
from login import Ui_Login



class cadastrar(QDialog):
    def __init__(self, *args, **kwargs):
        super(cadastrar, self).__init__(*args, **kwargs)
        self.ui = Ui_Cadastrar()
        self.ui.setupUi(self)
    




class telaPrincipal(QMainWindow):
    def __init__(self, *args, **kwargs):
        super(telaPrincipal, self).__init__(*args, **kwargs)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.actioncadastrar.triggered.connect(self.cadastrar)

    def cadastrar(self):
        self.window = cadastrar()
        self.window.show()
        
class login(QDialog):
    def __init__(self, *args, **kwargs):
        super(login,self).__init__(*args, **kwargs)
        self.ui = Ui_Login()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.login)


    def login(self):
        admin = "admin"
        senha = "admin"
        user = ""
        password = ""
        user = self.ui.lineEdit.text()
        password = self.ui.lineEdit_2.text()
        if (user == admin and password == senha):
            QMessageBox.information(self, "Login","Login efetuado com sucesso!")
            self.window = telaPrincipal()
            self.window.show()
            self.close()
        else:
            QMessageBox.information(self, "Login","Login não efetuado!")
            self.ui.lineEdit.setText("")
            self.ui.lineEdit_2.setText("")



app = QApplication(sys.argv)
if(QDialog.Accepted == True):
    window = login()
    window.show()
sys.exit(app.exec_())