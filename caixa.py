import sys
import webbrowser
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QIcon
from  PyQt5.QtWidgets import  QLabel, QApplication,  QWidget, QLineEdit, QVBoxLayout,  QTableWidget, QTableWidgetItem, QHBoxLayout, QMessageBox, QInputDialog

class CaixaProduto(QWidget):


    def __init__(self):
        super().__init__()

        self.total = 0.0
        self.linha = 0

        self.setWindowTitle("Caixa da Sorveteria")

        #------------------------Geometria da janela-----------------------------
        self.setGeometry(50,50,1200,820)
        self.setFixedSize(1200,820)
        #------------------------fim da geometria--------------------------------


        #-----------------icon-----------------------------------
        self.setWindowIcon(QIcon(".venv/icon_ice.png"))
        #-------------------fim-------------------------------------------


        #------------------Label de imagem----------------------------------------
        self.imagem_label = QLabel()
        self.imagem_label.setPixmap(QPixmap(".venv/ice.jpg"))
        self.imagem_label.setScaledContents(True)
        self.imagem_label.setFixedSize(600,300)
        #----------------------fim----------------------------------------

        #-------------------Label do Codigo do produto--------------------------
        self.codigo_label = QLabel("Codigo do Produto:")
        self.codigo_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.codigo_edit = QLineEdit()
        self.codigo_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        #---------------------------fim do codigo---------------------------------------

        #--------------------------Label do Nome do Produto--------------------------
        self.nome_produto_label = QLabel("Nome do Produto:")
        self.nome_produto_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.nome_produto_edit = QLineEdit()
        self.nome_produto_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        #--------------------------------fim do nome--------------------------------------

        #-------------------------Label de Descrição----------------------------------
        self.descricao_label = QLabel("Descrição do Produto:")
        self.descricao_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.descricao_edit = QLineEdit()
        self.descricao_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.descricao_edit.setFixedHeight(100)
        #----------------------------fim da descrição --------------------------------

        #-----------------------------Label de Quantidade----------------------------
        self.quantidade_label = QLabel("Quantidade do Produto:")
        self.quantidade_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")
        
        self.quantidade_edit = QLineEdit()
        self.quantidade_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        #--------------------------fim da quantidade------------------------------------------

        #-------------------------Label de preço--------------------------------------
        self.preco_label = QLabel("Preço do Produto:")
        self.preco_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.preco_edit = QLineEdit()
        self.preco_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        #---------------------------fim do preço-------------------------------------------------

        #-------------------total---------------------------------------------
        self.sub_label = QLabel("Sub Total:")
        self.sub_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")


        self.sub_edit = QLineEdit("Tecle F2 para salvar")
        
        self.sub_edit.setEnabled(False)
        self.sub_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        #---------------------------fim -------------------------------------------



        #-----------adicionar as label--------------------------------------------
        self.vertical_esquerda_layout = QVBoxLayout()
        self.vertical_esquerda_layout.addWidget(self.imagem_label)
        self.vertical_esquerda_layout.addWidget(self.codigo_label)
        self.vertical_esquerda_layout.addWidget(self.codigo_edit)
        self.vertical_esquerda_layout.addWidget(self.nome_produto_label)
        self.vertical_esquerda_layout.addWidget(self.nome_produto_edit)
        self.vertical_esquerda_layout.addWidget(self.descricao_label)
        self.vertical_esquerda_layout.addWidget(self.descricao_edit)
        self.vertical_esquerda_layout.addWidget(self.quantidade_label)
        self.vertical_esquerda_layout.addWidget(self.quantidade_edit)
        self.vertical_esquerda_layout.addWidget(self.preco_label)
        self.vertical_esquerda_layout.addWidget(self.preco_edit)
        self.vertical_esquerda_layout.addWidget(self.sub_label)
        self.vertical_esquerda_layout.addWidget(self.sub_edit)
        #-----------------------fim------------------------------------------------

        #-------------------------------------------------------------------------
       


        # Começo da parte da tabela para o lado Direito

        #--------------------Tabela---------------------------
        self.tabela = QTableWidget()
        self.tabela.setColumnCount(5)
        self.tabela.setRowCount(10)
        colunas = ["Código", "Nome do Produto", "Quantidade", "Preço Unitario", "Preço Total"]

        self.tabela.setHorizontalHeaderLabels(colunas) 
        self.tabela.setStyleSheet("QTableWidget{background: #F993CF}")
    
        self.vertical_direita_layout = QVBoxLayout()
        self.vertical_direita_layout.addWidget(self.tabela)
    
        #----------------fim-----------------------------------------------------------------

        #----------------------------total -------------------------------------------

        self.total_label = QLabel("Total a Pagar:")
        self.total_label.setStyleSheet("QLabel{font-size:20pt}")

        self.total_edit = QLineEdit("0,00")
        self.total_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.vertical_direita_layout.addWidget(self.total_label)
        self.vertical_direita_layout.addWidget(self.total_edit)
        #------------------------------fim----------------------------------------------



        
        # ------------------- Separar as colunas por cor ------------------------------------------
        self.coluna_esquerda_label = QLabel()
        self.coluna_esquerda_label.setStyleSheet("QLabel{background-color: #EFDCFA}")
        
        self.coluna_esquerda_label.setLayout(self.vertical_esquerda_layout)

        self.coluna_direita_label = QLabel()
        self.coluna_direita_label.setStyleSheet("QLabel{background-color: #F9DCFA}")
        self.coluna_direita_label.setFixedSize(600,800)

        self.coluna_direita_label.setLayout(self.vertical_direita_layout)
        # -----------------------------fim--------------------------------------------------

        
        self.horizontal_layout = QHBoxLayout()
        

    



        #-------------------adicionar as coisas----------------------------
        self.horizontal_layout.addWidget(self.coluna_esquerda_label)
        self.horizontal_layout.addWidget(self.coluna_direita_label)
        #-----------------------fim-----------------------------------------

        #------------ Precisa disso para ter a imagens nos locais certos-----------------
        self.setLayout(self.horizontal_layout)

        self.keyPressEvent = self.capturaTecla
    
    def capturaTecla(self, e): #e de evento
        if(e.key()==Qt.Key_F2):
           # print(self.quantidade_edit.text())  esse e o passo a passo de como chegar no final. Mas não precisa fazer tudo isso.
           # print(self.preco_edit.text())
           # print(float(self.quantidade_edit.text()) * float(self.preco_edit.text()))
            self.sub_edit.setText(str(float(self.quantidade_edit.text()) * float(self.preco_edit.text())))


        elif(e.key()==Qt.Key_F3):
            #print(self.codigo_edit.text()) teste
            self.tabela.setItem(self.linha,0,QTableWidgetItem(self.codigo_edit.text()))
            self.tabela.setItem(self.linha,1,QTableWidgetItem(self.nome_produto_edit.text()))
            self.tabela.setItem(self.linha,2,QTableWidgetItem(self.quantidade_edit.text()))
            self.tabela.setItem(self.linha,3,QTableWidgetItem(self.preco_edit.text()))
            self.tabela.setItem(self.linha,4,QTableWidgetItem(self.sub_edit.text()))

            self.linha = self.linha + 1
            
            self.total = self.total + float(self.sub_edit.text())
            self.total_edit.setText(str(self.total))

        elif(e.key()==Qt.Key_F4):
            op = QMessageBox.question(self,"Pagamento","Deseja efetuar pagameto?")

            if op == QMessageBox.Yes:
                rs,ok = QInputDialog().getText(self,"Forma pagamento","Escolha uma forma de pagamento:\n1 - Pix\n2 - Cartão de Credito\n3 - Cartão de Debido\n4 - Dinheiro\n5 - Voucher ")
                if ok :
                     # Vamos criar uma lista para guardar dodos os dados da tabela para cirar uma nota fiscal
                        dados = []
                        for linha  in range(self.tabela.rowCount()):
                            dados_linha = []
                            for coluna in range(self.tabela.columnCount()):
                                item = self.tabela.item(linha, coluna)
                                if item:
                                        dados_linha.append(item.text())
                                else:
                                     break
                            # dados_linha.append("")

                            dados.append(dados_linha)

                        nota =  """
                                    <html>
                                    <head>
                                    <title> Nota Fiscal </title>
                                    <style>
                                        body{
                                        text-align:center
                                        }
                                        table{
                                        margin-left:auto;
                                        margin-right:auto;
                                        border:5px solid pink;
                                        }
                                    
                                    </style>
                                    </head>
                                    <body>
                                    <h1> Nota Fiscal de Compra </h1>
                                    <table>
                                    <tr>
                                        <th>Código</th>
                                        <th>Descrição</th>
                                        <th>Qtd.</th>
                                        <th>Preço</th>
                                        <th>Preço Total</th>
                                    </tr>
                                """   #---------colocar as linhas no html-------------
                        for lin in dados:
                            nota = nota+"<tr>"
                            for col in lin:
                                nota = nota +"<td>" +col+ "</td>"
                            nota = nota+"</tr>"
                        nota = nota + """
                                    <tr>
                                        <td>12</td>
                                        <td>Sorvete de menta</td>
                                        <td> 5 </td>
                                        <td> R$ 1,20 </td>
                                        <td> R$ 6,00 </td>
                                    </tr>
                                    </table>
                                    </body>
                                    </html>
                                """
                        arq =open("nota.html","w")
                        arq.write(nota)
                        arq.close()
                        webbrowser.open("nota.html")
            else:
                print("Não pagar")

  

app = QApplication(sys.argv)
janela = CaixaProduto()
janela.show()
app.exec_()