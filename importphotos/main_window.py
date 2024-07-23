"""Main module for ImportPhotos"""
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPalette, QColor
from PyQt5.QtWidgets import QMainWindow, QPushButton, QFileDialog, QWidget, QComboBox, QVBoxLayout, QHBoxLayout, QLabel


class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()

        self.setWindowTitle("My App")

        layout = QVBoxLayout()

        label = QLabel("Import Photos")
        font = label.font()
        font.setPointSize(30)
        label.setFont(font)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)
        layout.addWidget(FileSelectWidget())

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

class FileSelectWidget(QWidget):
    #source_photos = Folder(source_dir)
    #found_photos = source_photos.get_files_with_extension(file_extensions, args.recursive, args.verbose)
    def __init__(self):
        super(FileSelectWidget, self).__init__()
        self.setAutoFillBackground(True)
        layout = QHBoxLayout()
        combo = QComboBox()
        combo.setEditable(True)
        layout.addWidget(combo)
        button = QPushButton("Press me for a dialog!")
        button.clicked.connect(self.button_clicked)  
        layout.addWidget(button)
        self.setLayout(layout)      

    def button_clicked(self, s):
        dir = QFileDialog.getExistingDirectory(self, "Open Directory",
            "/home",
            QFileDialog.ShowDirsOnly
            | QFileDialog.DontResolveSymlinks)