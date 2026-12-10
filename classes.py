from PyQt5.QtWidgets import (
    QLabel,
    QWidget,
    QPushButton,
    QHBoxLayout,
    QComboBox
)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import os
from shutil import copy
class Image(QWidget):
    def __init__(self, img:bytes, skin_origin:str):
        super().__init__()
        #initialzing widgets 
        self.hlayout = QHBoxLayout()
        self.path = skin_origin
        # self.img_dir = img_dir
        self.label = QLabel()

        pixmap = QPixmap()
        pixmap.loadFromData(img)

        self.label.setPixmap(
            pixmap.scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )
        self.button = QPushButton('Add to Skin')

        #adding event on button click
        self.button.clicked.connect(self.Add_element)

        #adding widgets to layout
        self.hlayout.addWidget(self.label)
        self.hlayout.addWidget(self.button)

        self.setLayout(self.hlayout)
    def Add_element(self):
        """
        Controls combo box menu and adds element to the selected skin.
        """

        combo = QComboBox()
        
        combo.addItems(os.listdir(self.path))
        self.hlayout.addWidget(combo)
        combo.currentIndexChanged.connect(lambda: copy(self.img_dir, (self.path + "\\" + combo.currentText())))
        combo.currentIndexChanged.connect(combo.deleteLater)















