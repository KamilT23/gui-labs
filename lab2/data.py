from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot


class Data(QObject):
    rub_changed = pyqtSignal(float)
    dollar_changed = pyqtSignal(float)
    euro_changed = pyqtSignal(float)

    def __init__(self):
        super().__init__()
        self.dollar_rate = 90
        self.euro_rate = 100

    @pyqtSlot(float)
    def from_rub(self, value):
        self.dollar_changed.emit(value / self.dollar_rate)
        self.euro_changed.emit(value / self.euro_rate)

    @pyqtSlot(float)
    def from_dollar(self, value):
        rub = value * self.dollar_rate
        self.rub_changed.emit(rub)
        self.euro_changed.emit(rub / self.euro_rate)

    @pyqtSlot(float)
    def from_euro(self, value):
        rub = value * self.euro_rate
        self.rub_changed.emit(rub)
        self.dollar_changed.emit(rub / self.dollar_rate)
