from PyQt5.QtWidgets import (
  QMainWindow, 
  QApplication, 
  QPushButton,
  QLineEdit,
  QVBoxLayout,
  QGroupBox,
  QComboBox,
  QMessageBox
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

    self.form = self.findChild(QVBoxLayout, 'vLayout')
    self.group = self.findChild(QGroupBox, 'groupBox')


  def populate_layout(self):
    if self.form.count() > 0:
      for i in reversed(range(self.form.count())): 
        self.form.itemAt(i).widget().deleteLater()
    
    list_of_images: list[Image] = self.con.get_element_img_list()

    for image in list_of_images:
       self.form.addWidget(image)




  # def populate_layout(self, list_of_elements: list):
  #   """
  #   Populate the UI with the desired elements

  #   layout (QVBoxLayout): The layout your populating\n
  #   element (str):  The element you want to populate the UI with\n
  #   element_dict (dict): The dict holding all of the elements
  #   """
  #   #clearing the layout if has more than 0 elements
  #   if self.form.count() > 0:
  #     for i in reversed(range(self.form.count())): 
  #       self.form.itemAt(i).widget().deleteLater()
      
  #   for image in list_of_elements:
  #      self.form.addWidget(image)
       
  def scrape(self)->None:
    #scrapes the given folder for skin elements 
    if len(self.skin_folder.text()):
      self.con.scrape_add_element(self.skin_folder.text())
    else:
        message = QMessageBox(self)
        message.setText("Please Enter a path")    
        message.exec()
        
  
app = QApplication(sys.argv)

UIWindow = UI()
app.exec_()

