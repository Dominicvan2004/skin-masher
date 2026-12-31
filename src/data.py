from sqlmodel import Session,SQLModel,Field,select
from sqlalchemy import Engine, delete
from os import listdir
from pathlib import Path
from classes import Image
from time import sleep



#SQLModel to represent a skin element
class Element(SQLModel, table=True):
    skin_origin: str = Field(max_length=100)
    element_id: str = Field(primary_key=True)
    element: bytes


#scrape files then add them to db 
class db_connection:
  def __init__(self, engine: Engine):
      """    
        Args:
          engine: SQLAlchemy engine to establish a connection with the db
        """
      self.engine: Engine = engine
      
  def is_db_empty(self) ->bool:
    with Session(self.engine) as session:
      return session.exec(select(Element.element_id).limit(1)).first() is None

  def scrape_add_element(self, skin_folder_path: str, data_replaced: bool = False) -> None:
    """    
    Args:
      skin_folder_path(str): A folder path to a users osu skin folder
    """
     
    element_list: list[Element] = []
    #go through each skin and all of their elements 
    for skin in listdir(skin_folder_path):
      for element in listdir(Path(skin_folder_path,skin)):
        if "." not in element:
          continue
        #make a new element object and append it to element_list
        inst: Element = Element(
          skin_origin=skin,
          element_id= str(Path(skin_folder_path, skin, element)),
          element= Path(skin_folder_path, skin, element).read_bytes()
        )
        element_list.append(inst)

    if not element_list:
      raise ValueError("No skin elements were found in the selected folder.")

    with Session(self.engine) as session:
      if data_replaced:
        session.exec(delete(Element))
      session.add_all(element_list)
      session.commit()


  def get_element_img_list(self, skin_folder: Path) -> list[Image]:
    """
    Args:
      Gets all the cursors from the db and returns them as a list of images 
    """

    with Session(self.engine) as session:
      statement = select(Element)
      #casting all of the elements to the Image class 
      return [Image(i.element,skin_folder, i.element_id) for i in list(session.exec(statement).all())]

  
