from PyQt5.QtWidgets import (
  QMainWindow, 
  QApplication, 
  QPushButton,
  QLineEdit,
  QVBoxLayout,
  QGroupBox,
  QComboBox,
  QMessageBox,
  QFileDialog
  )
from PyQt5 import uic, QtCore
from sqlmodel import SQLModel, create_engine
from classes import Image
import sys
import os
from data import (
  db_connection
)
from data import Element
from pathlib import Path


class UI(QMainWindow):

  def __init__(self):
    super(UI, self).__init__()
    uic.loadUi("app.ui", self)
    self.ui_init()
    engine = create_engine("sqlite:///database.db")
    SQLModel.metadata.create_all(engine)
    self.con = db_connection(engine=engine)

    self.folder_button.clicked.connect(self.scrape)
    self.element_button.clicked.connect(self.populate_layout)
    self.browse_button.clicked.connect(self.browse_for_skin_folder)
    self.group.setLayout(self.form)
    self.show()

  def ui_init(self) -> None:
    """
    Initialize all of the QT elements
    """
    self.skin_folder: QLineEdit = self.findChild(QLineEdit, "skinFolder")
    self.element_combo: QComboBox = self.findChild(QComboBox, "elements")
    self.folder_button: QPushButton = self.findChild(QPushButton, "folder_button")
    self.element_button: QPushButton = self.findChild(QPushButton, "elementButton")
    self.browse_button: QPushButton = self.findChild(QPushButton, "browseButton")

    self.form = self.findChild(QVBoxLayout, 'vLayout')
    self.group = self.findChild(QGroupBox, 'groupBox')


  def populate_layout(self):
    if self.form.count() > 0:
      for i in reversed(range(self.form.count())): 
        self.form.itemAt(i).widget().deleteLater()
    
    list_of_images: list[Image] = self.con.get_element_img_list( self.skin_folder.text())

    for image in list_of_images:
       self.form.addWidget(image)
       
  def scrape(self)->None:
    skin_folder_path = self.skin_folder.text().strip()
    if not skin_folder_path:
        message = QMessageBox(self)
        message.setText("Please Enter a path")    
        message.exec()
        return

    data_replaced = False
    if not self.con.is_db_empty():
      answer = QMessageBox.warning(
        self,
        "Replace Previous Skin Data?",
        "The database already contains skin elements. Scraping this folder will replace them, and previous skin elements may be lost. Continue?",
        QMessageBox.Yes | QMessageBox.No,
        QMessageBox.No
      )
      if answer != QMessageBox.Yes:
        return
      data_replaced = True

    try:
      self.con.scrape_add_element(skin_folder_path, data_replaced=data_replaced)
    except (OSError, ValueError) as error:
      message = QMessageBox(self)
      message.setText(f"Could not scrape this skin folder: {error}")
      message.exec()
      return

    self.populate_layout()

  def browse_for_skin_folder(self) -> None:
    folder = QFileDialog.getExistingDirectory(
      self,
      "Select Skin Folder",
      self.skin_folder.text()
    )
    if folder:
      self.skin_folder.setText(folder)
        
  
app = QApplication(sys.argv)

UIWindow = UI()
app.exec_()

