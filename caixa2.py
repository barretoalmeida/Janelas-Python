import sys
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QWidget, QLabel,  QVBoxLayout,  QHBoxLayout

class Caixa2(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(50,50,1200,800)


        #Criar os elementos que iram para a coluna esquerda
        #Criar uma lenel para adicionar uma imagem e depois adicionar a coluna esquerda

        self.imagem_label = QLabel()
        self.imagem_label.setPixmap(QPixmap(".venv/ice.jpg"))
        self.imagem_label.setScaledContents(True)
        self.imagem_label.setFixedSize(600,300)

        self.codigo_produto_label = QLabel("Codigo do Produto")



        # adicionar os elementos que ficaram ao lado esquerdo a um layout vertical que será aplicado na coluna da esquerda
        self.vertical_esquerda_layout = QVBoxLayout()
        self.vertical_esquerda_layout.addWidget(self.imagem_label)
        self.vertical_esquerda_layout.addWidget(self.codigo_produto_label)

       

        self.coluna_esquerda_label = QLabel()
        self.coluna_esquerda_label.setStyleSheet("QLabel{background-color: red}")

        #adicionar o layout vertical esquerda da coluna esquerda
        self.coluna_esquerda_label.setLayout(self.vertical_esquerda_layout)

        self.coluna_direita_label = QLabel()
        self.coluna_direita_label.setStyleSheet("QLabel{background-color: blue}")

        self.horizontal_layout = QHBoxLayout() #Adicionar a coluna na esqueda no layout horizontal
        self.horizontal_layout.addWidget(self.coluna_esquerda_label)
        self.horizontal_layout.addWidget(self.coluna_direita_label)
        # adicionar o layout horizontal na tela 

        self.setLayout(self.horizontal_layout)

app =QApplication(sys.argv)
janela = Caixa2()
janela.show()
app.exec_()
