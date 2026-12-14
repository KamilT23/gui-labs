import sys
from pathlib import Path

from PyQt5.QtCore import QUrl, QObject, QTimer, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import QApplication
from PyQt5.QtQml import QQmlApplicationEngine


class Interface(QObject):
    saveRequested = pyqtSignal(str)
    saveStatus = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.path = Path(__file__).resolve().parent / 'autosave.png'
        self.timer = QTimer(self)
        self.timer.setInterval(5000)
        self.timer.timeout.connect(self.save_canvas)

    @pyqtSlot()
    def start(self):
        self.timer.start()

    @pyqtSlot()
    def save_canvas(self):
        self.saveRequested.emit(str(self.path))

    @pyqtSlot(bool)
    def save_result(self, success):
        self.saveStatus.emit('Сохранено в autosave.png' if success else 'Ошибка сохранения')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    interface = Interface()
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty('_backend', interface)
    path = Path(__file__).resolve().parent / 'mainWindow.qml'
    engine.load(QUrl.fromLocalFile(str(path)))
    if not engine.rootObjects():
        sys.exit(-1)
    sys.exit(app.exec_())
