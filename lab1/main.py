import sys
from pathlib import Path

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QFileDialog, QMessageBox


BASE_DIR = Path(__file__).resolve().parent


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Лабораторная работа 1')
        self.resize(440, 300)

        self.label = QLabel('Надпись')
        self.label.setAlignment(Qt.AlignCenter)
        self.button1 = QPushButton('Кнопка 1')
        self.button2 = QPushButton('Кнопка 2')
        self.button1.clicked.connect(self.show_picture)
        self.button2.clicked.connect(self.change_shape)

        buttons = QHBoxLayout()
        buttons.addWidget(self.button1)
        buttons.addWidget(self.button2)
        layout = QVBoxLayout(self)
        layout.addWidget(self.label, 1)
        layout.addLayout(buttons)
        self.shape_window = None

    def show_picture(self):
        pixmap = QPixmap(str(BASE_DIR / 'picture.png'))
        self.label.setPixmap(pixmap.scaled(200, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def change_shape(self):
        filename, _ = QFileDialog.getOpenFileName(self, 'Выберите PNG', str(BASE_DIR), 'PNG (*.png)')
        if not filename:
            return
        pixmap = QPixmap(filename)
        if pixmap.isNull() or not pixmap.hasAlphaChannel():
            QMessageBox.warning(self, 'Ошибка', 'Нужно PNG-изображение с прозрачностью')
            return
        self.shape_window = ShapeWindow(self, pixmap)
        self.shape_window.move(self.geometry().topLeft())
        self.shape_window.show()
        self.hide()


class ShapeWindow(QWidget):
    def __init__(self, owner, pixmap):
        super().__init__(None, Qt.FramelessWindowHint | Qt.Window)
        self.owner = owner
        self.setAttribute(Qt.WA_TranslucentBackground)
        pixmap = pixmap.scaled(500, 500, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        label = QLabel(self)
        label.setPixmap(pixmap)
        label.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.setFixedSize(pixmap.size())
        label.resize(pixmap.size())
        self.setMask(pixmap.mask())
        self.setToolTip('Нажмите на изображение, чтобы вернуться')

    def mousePressEvent(self, event):
        self.close()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)

    def closeEvent(self, event):
        self.owner.show()
        super().closeEvent(event)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())
