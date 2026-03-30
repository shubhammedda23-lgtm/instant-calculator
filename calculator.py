from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Instant Calculator')
        self.setGeometry(600, 350, 320, 200) 
        self.operation = None
        self.initUI()

    def initUI(self):
        QLabel('Number 1:', self).move(20, 20)
        self.num1_input = QLineEdit(self)
        self.num1_input.move(100, 20)
        self.num1_input.setFixedWidth(180)

        QLabel('Number 2:', self).move(20, 60)
        self.num2_input = QLineEdit(self)
        self.num2_input.move(100, 60)
        self.num2_input.setFixedWidth(180)

        ops = {'+': (20, 100), '-': (90, 100), '*': (160, 100), '/': (230, 100)}
        for op, pos in ops.items():
            btn = QPushButton(op, self)
            btn.move(pos[0], pos[1])
            btn.setFixedWidth(60)
            btn.clicked.connect(lambda _, o=op: self.set_and_calculate(o))

        self.result_label = QLabel('Result:', self)
        self.result_label.move(20, 150) 
        self.result_label.setFixedWidth(270)

    def set_and_calculate(self, op):
        self.operation = op
        self.calculate()

    def calculate(self):
        try:
            num1 = float(self.num1_input.text())
            num2 = float(self.num2_input.text())

            if self.operation == '+': result = num1 + num2
            elif self.operation == '-': result = num1 - num2
            elif self.operation == '*': result = num1 * num2
            elif self.operation == '/': result = num1 / num2
            else:
                self.result_label.setText('Error: No operation selected.')
                return
            
            self.result_label.setText(f'Result: {result}')

        except ValueError:
            self.result_label.setText('Error: Invalid input.')
        except ZeroDivisionError:
            self.result_label.setText("Error: Cannot divide by zero.")