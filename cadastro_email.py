import sys
import tkinter as tk
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QVBoxLayout, QHBoxLayout, QCheckBox
from  PyQt5.QtCore import Qt



class CadastroEmail(QWidget):
    def __init__(self):
        super().__init__()

        #----------------------Tamanho da janela-----------------------------
        self.setWindowTitle("Welcome  Login")
        self.setGeometry(100,100,500,800)
        self.setFixedSize(500,800)
        #------------------fim da tamanho--------------------------------------

        #---------------Icon-----------------------------
        self.setWindowIcon(QIcon(".venv/email.png"))
        #--------------------fim do icon-----------------
 
        #-----------cor de fundo --------------------------------------------------
        self.fundo_label =QLabel()
        self.fundo_label.setStyleSheet("QLabel{background-color: #FfFFFf}")
        #----------- fim da cor de fundo ------------------------------------------

        
        #----------parter superior------------------------------------------
        self.superior_label = QLabel()
        self.superior_label.setScaledContents(True)
        
        
        
        # ---------------titulo------------------------------------
        self.v_controles = QVBoxLayout()
        self.v_titulos = QVBoxLayout()
        self.v_titulos.setSpacing(-5)
    
        self.titulo_label = QLabel("Welcome to email")
        self.titulo_label.setStyleSheet("QLabel{font-family: Book Antiqua; font-size:15pt}")
        self.titulo_label.setAlignment(Qt.AlignCenter)
        self.v_titulos.addWidget(self.titulo_label)
        # ------------------fim do titulo ---------------------------------------------------------

        # --------------------frase dois (titulo) ---------------------------
        self.frase_label = QLabel("Please login to your account")
        self.frase_label.setStyleSheet("QLabel{font-family: Book Antique; font-size:10pt; color: #333333}")
        self.frase_label.setAlignment(Qt.AlignCenter)
        self.frase_label.setContentsMargins(0,0,0,50)
        self.v_titulos.addWidget(self.frase_label)
        self.v_controles.addLayout(self.v_titulos)
        # ------------------fim da frase---------------------------------

        # --------------------Adicionar email -----------------------------
        self.email_label = QLabel("Email Address")
        self.email_label.setStyleSheet("QLabel{font-family: Book Antique; font-size: 10pt; color: #808080}")
        self.email_label.setAlignment(Qt.AlignCenter)
        self.v_controles.addWidget(self.email_label)
        
        self.email_edit = QLineEdit()
        self.email_edit.setStyleSheet("QLineEdit{font-size:15pt; border: 2px solid #333333; border-radius: 10px}")
        self.email_edit.setContentsMargins(0,0,0,10)
        self.v_controles.addWidget(self.email_edit)
        #----------------------fim do email--------------------------------------

        # -------------------Password-----------------------------------------
        self.password_label = QLabel("Password")
        self.password_label.setStyleSheet("QLabel{font-family: Book Antique; font-size:10pt; color: #808080}")
        self.password_label.setAlignment(Qt.AlignCenter)
        self.v_controles.addWidget(self.password_label)

        self.password_edit = QLineEdit()
        self.password_edit.setStyleSheet("QLineEdit{font-size:15pt; border: 2px solid #333333; border-radius: 10px}")
        self.password_edit.setContentsMargins(0,0,0,10)
        self.v_controles.addWidget(self.password_edit)
        # ----------------------fim da password-------------------------------------

        # --------------------------- Botao pqueno ------------------------
        self.horizontal_layout = QHBoxLayout()
        self.checkbox = QCheckBox("Remember-me")
        self.checkbox.setStyleSheet("font-family: Book Antique; font-size:10pt; color: #808080; margin-top:5px")
        self.horizontal_layout.addWidget(self.checkbox)
        
        self.horizontal_label = QLabel()
        self.horizontal_label.setLayout(self.horizontal_layout)
        self.v_controles.addWidget(self.horizontal_label)
        # ------------------------- fim ---------------------------------------------

        #-------------------------- Forgot--------------------------------------
        self.forgot_label = QLabel("Forgot your password?")
        self.forgot_label.setStyleSheet("font-family: Book Antique; font-size:10pt; color: #28B9FC")
        self.horizontal_layout.addWidget(self.forgot_label)
        self.forgot_label.setAlignment(Qt.AlignCenter)
        # ----------------------fim do forgot -------------------------------------------

        # ------------------ imagem do botao -------------------------------
        self.imagem_label = QLabel()
        self.imagem_label.setPixmap(QPixmap(".venv/botao.png"))
        self.imagem_label.setScaledContents(True)
        self.imagem_label.setFixedSize(100,50)
        self.v_controles.addWidget(self.imagem_label,alignment=Qt.AlignCenter)
        # -----------------------fim da imagem -----------------------------

        # ----------------------Novo user -----------------------------------
        self.user_label = QLabel("New user?Create an Account")
        self.user_label.setText('<span style ="color: #808080; font-size:10px;">New user?<span> "<a href="#" style ="color:#28B9FC; text-decoration:underline; font-weight: bold;">Create an Account</a>')
        self.user_label.setAlignment(Qt.AlignCenter)
        self.v_controles.addWidget(self.user_label) 
        # --------------------fim do user ------------------------------------

        # ---------------------or----------------------------------------------
        self.or_label = QLabel("OR")
        self.or_label.setStyleSheet("QLabel{font-family: Book Antique; font-size:10pt; color: #808080}")
        self.or_label.setAlignment(Qt.AlignCenter)
        self.v_controles.addWidget(self.or_label)
        # ------------------fim do or ----------------------------------------
        self.superior_label.setLayout(self.v_controles)
        #--------------fim da parte superior --------------------------------


        #------------------parte inferior -----------------------------------------------
        self.inferior_label = QLabel()
        self.inferior_label.setStyleSheet("QLabel{background-color: #070223}")
        self.inferior_label.setFixedHeight(160)

        self.h_i_controles = QHBoxLayout()
       

        self.inferior_label.setLayout(self.h_i_controles)

        # -----------------imagens------------------------------------------------
        self.face_label = QLabel()
        self.face_label.setPixmap(QPixmap(".venv/facebook.png"))
        self.face_label.setScaledContents(True)
        self.face_label.setFixedSize(160,60)
        self.h_i_controles.addWidget(self.face_label)
        
        self.goo_label = QLabel()
        self.goo_label.setPixmap(QPixmap(".venv/google.png"))
        self.goo_label.setScaledContents(True)
        self.goo_label.setFixedSize(160,60)
        self.h_i_controles.addWidget(self.goo_label)
        
        # ---------------fim da parte inferior ----------------------------------


        

        # -------------vertical -------------------------------------------
        self.vertical_layout = QVBoxLayout()
        self.vertical_layout.addWidget(self.superior_label)
        self.vertical_layout.addWidget(self.inferior_label)
        self.setLayout(self.vertical_layout)
        # -----------------fim vertical ---------------------------------------







app = QApplication(sys.argv)
janela = CadastroEmail()
janela.show()
app.exec_()