import sys
from PyQt6.QtWidgets import QApplication, QDialog 
from interfaz import Ui_Dialog 

class MiVentana(QDialog): 
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)


        self.operaciones = ""

        self.botones_numeros = {
            self.ui.pushButton_11: "0",
            self.ui.pushButton_14: "1",
            self.ui.pushButton_15: "2",
            self.ui.pushButton_13: "3",
            self.ui.pushButton_5:  "4",
            self.ui.pushButton_6:  "5",
            self.ui.pushButton_7:  "6",
            self.ui.pushButton:    "7",
            self.ui.pushButton_2:  "8",
            self.ui.pushButton_3:  "9",
            self.ui.pushButton_10:  "."
        }

        for boton, valor in self.botones_numeros.items():
            boton.clicked.connect(lambda ch, v=valor: self.escribir_numero(v))

        self.ui.pushButton_16.clicked.connect(lambda: self.escribir_numero("+"))
        self.ui.pushButton_8.clicked.connect(lambda: self.escribir_numero("-"))
        self.ui.pushButton_4.clicked.connect(lambda: self.escribir_numero("*"))
        self.ui.pushButton_20.clicked.connect(lambda: self.escribir_numero("/"))

        self.ui.pushButton_9.clicked.connect(self.calcular_resultado)

        self.ui.pushButton_18.clicked.connect(self.limpiar_todo)
        self.ui.pushButton_19.clicked.connect(self.limpiar_todo)

    def escribir_numero(self,valor):
        self.operaciones += valor
        self.ui.label.setText(self.operaciones)

    def limpiar_todo(self):
        self.operaciones = ""
        self.ui.label.setText("0")

    def calcular_resultado(self):
        try:
            resultado = str(eval(self.operaciones))
            self.ui.label.setText(resultado)
            self.operaciones = resultado
        except Exception:
            self.ui.label.setText("Error de nota pa")
            self.operaciones = ""




if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = MiVentana()
    ventana.show()
    sys.exit(app.exec())