import sys

from PyQt5.QtSql import QSqlDatabase, QSqlQueryModel
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QGridLayout,
                             QTabWidget, QTableView, QPushButton, QComboBox, QFileDialog,
                             QMessageBox, QInputDialog, QHeaderView)


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Работа с SQLite')
        self.resize(900, 520)
        self.db = QSqlDatabase.addDatabase('QSQLITE', 'lab3')
        self.db.setConnectOptions('QSQLITE_OPEN_READONLY')

        menu = self.menuBar().addMenu('Menu')
        self.open_action = menu.addAction('Set connection', self.open_connection)
        self.close_action = menu.addAction('Close connection', self.close_connection)

        self.bt1 = QPushButton('SELECT Column')
        self.bt2 = QPushButton('Query2: таблицы')
        self.bt3 = QPushButton('Query3: индексы')
        self.custom_button = QPushButton('SQL-запрос')
        self.columns = QComboBox()
        self.columns.addItems(['Выберите колонку', 'type', 'name', 'tbl_name', 'rootpage', 'sql'])
        self.bt1.clicked.connect(lambda: self.run_query('SELECT name FROM sqlite_master', 1))
        self.bt2.clicked.connect(lambda: self.run_query("SELECT * FROM sqlite_master WHERE type = 'table'", 3))
        self.bt3.clicked.connect(lambda: self.run_query("SELECT * FROM sqlite_master WHERE type = 'index'", 4))
        self.custom_button.clicked.connect(self.custom_query)
        self.columns.currentIndexChanged.connect(self.select_column)

        controls = QGridLayout()
        controls.addWidget(self.bt1, 0, 0)
        controls.addWidget(self.columns, 0, 1)
        controls.addWidget(self.bt2, 1, 0)
        controls.addWidget(self.bt3, 1, 1)
        controls.addWidget(self.custom_button, 2, 0, 1, 2)

        self.tabs = QTabWidget()
        self.models = []
        for i in range(5):
            table = QTableView()
            model = QSqlQueryModel(self)
            table.setModel(model)
            table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
            table.horizontalHeader().setStretchLastSection(True)
            self.models.append(model)
            self.tabs.addTab(table, f'Tab{i + 1}')

        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.addLayout(controls)
        layout.addWidget(self.tabs)
        self.setCentralWidget(widget)
        self.set_connected(False)
        self.statusBar().showMessage('Нет соединения')

    def set_connected(self, connected):
        for widget in (self.bt1, self.bt2, self.bt3, self.columns, self.custom_button, self.close_action):
            widget.setEnabled(connected)

    def open_connection(self):
        filename, _ = QFileDialog.getOpenFileName(self, 'Выберите БД', '', 'SQLite (*.db *.sqlite *.sqlite3);;Все файлы (*)')
        if not filename:
            return
        self.close_connection()
        self.db.setDatabaseName(filename)
        if not self.db.open():
            QMessageBox.critical(self, 'Ошибка', self.db.lastError().text())
            return
        self.set_connected(True)
        if not self.run_query('SELECT * FROM sqlite_master', 0):
            self.close_connection()
            return
        self.statusBar().showMessage(filename)

    def close_connection(self):
        for model in self.models:
            model.clear()
        self.db.close()
        self.columns.setCurrentIndex(0)
        self.tabs.setCurrentIndex(0)
        self.set_connected(False)
        self.statusBar().showMessage('Нет соединения')

    def run_query(self, sql, tab):
        if not self.db.isOpen():
            return False
        model = self.models[tab]
        model.setQuery(sql, self.db)
        if model.lastError().isValid():
            QMessageBox.warning(self, 'Ошибка запроса', model.lastError().text())
            return False
        self.tabs.setCurrentIndex(tab)
        return True

    def select_column(self, index):
        if index > 0:
            self.run_query(f'SELECT {self.columns.currentText()} FROM sqlite_master', 2)

    def custom_query(self):
        sql, ok = QInputDialog.getMultiLineText(self, 'SQL-запрос', 'Введите SELECT:', 'SELECT * FROM sqlite_master')
        if ok and sql.strip():
            if not sql.lstrip().upper().startswith(('SELECT ', 'SELECT\n', 'WITH ', 'WITH\n')):
                QMessageBox.warning(self, 'Ошибка', 'Допустимы запросы SELECT и WITH')
                return
            self.run_query(sql, 4)

    def closeEvent(self, event):
        self.close_connection()
        super().closeEvent(event)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())
