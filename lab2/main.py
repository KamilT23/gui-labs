import sys

from PyQt5.QtCore import QSignalBlocker
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QFormLayout, QDoubleSpinBox, QLabel

from data import Data


class Some(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Конвертер валют')
        self.resize(350, 180)
        self.data = Data()

        self.rub = self.create_field(100_000_000)
        self.dollar = self.create_field(100_000_000 / self.data.dollar_rate)
        self.euro = self.create_field(100_000_000 / self.data.euro_rate)

        widget = QWidget()
        layout = QFormLayout(widget)
        layout.addRow('Рубли (RUB)', self.rub)
        layout.addRow('Доллары (USD)', self.dollar)
        layout.addRow('Евро (EUR)', self.euro)
        layout.addRow(QLabel('1 USD = 90 RUB, 1 EUR = 100 RUB'))
        self.setCentralWidget(widget)

        self.rub.valueChanged.connect(self.data.from_rub)
        self.dollar.valueChanged.connect(self.data.from_dollar)
        self.euro.valueChanged.connect(self.data.from_euro)
        self.data.rub_changed.connect(lambda value: self.update_field(self.rub, value))
        self.data.dollar_changed.connect(lambda value: self.update_field(self.dollar, value))
        self.data.euro_changed.connect(lambda value: self.update_field(self.euro, value))

    def create_field(self, maximum):
        field = QDoubleSpinBox()
        field.setDecimals(2)
        field.setRange(0, maximum)
        field.setGroupSeparatorShown(True)
        return field

    def update_field(self, field, value):
        blocker = QSignalBlocker(field)
        field.setValue(value)
        del blocker


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Some()
    window.show()
    sys.exit(app.exec_())
