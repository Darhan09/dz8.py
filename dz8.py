from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton,
    QListWidget, QMessageBox
)
import sys


class ShoppingListApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Shopping List by Geeks")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout()
       
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите товар...")
        layout.addWidget(self.input_field)

        self.add_button = QPushButton("Добавить")
        self.add_button.clicked.connect(self.add_item)
        layout.addWidget(self.add_button)

        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)

        self.remove_button = QPushButton("Удалить выбранное")
        self.remove_button.clicked.connect(self.remove_selected)
        layout.addWidget(self.remove_button)

        self.setLayout(layout)

    def add_item(self):
        text = self.input_field.text().strip()
        if text:
            self.list_widget.addItem(text)
            self.input_field.clear()
        else:
            QMessageBox.warning(self, "Ошибка", "Поле ввода пустое!")

    def remove_selected(self):
        selected_items = self.list_widget.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Ошибка", "Ничего не выбрано!")
            return
        for item in selected_items:
            self.list_widget.takeItem(self.list_widget.row(item))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ShoppingListApp()
    window.show()
    sys.exit(app.exec())
