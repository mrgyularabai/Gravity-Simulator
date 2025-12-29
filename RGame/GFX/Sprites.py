#----------------------------------
#----------------------------------
#            Imports
#----------------------------------
#----------------------------------
from tkinter import*
from ..SDL.Math import*;
from .Appearance import*
from .Size import*
import os 

#----------------------------------
#----------------------------------
#            Appearance
#----------------------------------
#----------------------------------

  
#----------------------------------
#----------------------------------
#            Base
#----------------------------------
#----------------------------------
'''
class RG_Ball(RG_Sprite):
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    def __init__(self, position:RG_Position2D = RG_Position2D(0,0), velocity:RG_Velocity2D = RG_Velocity2D(0,0), radius:Decimal = 25, color:str = "Black", name:str = "ball"):
        self.Radius = radius
        self.Color = color;
        super().__init__(position = position, velocity = velocity, appearance = Rg_App_Circle(self.Radius,self.Color,RG_Vector2D(self.Radius,self.Radius)), name=name);
        pass;
    
    pass;

class RG_Rectangle(RG_Sprite):
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    def __init__(self, position:RG_Position2D = RG_Position2D(0,0), width:Decimal = 25, height:Decimal = 25, velocity:RG_Velocity2D = RG_Velocity2D(0,0), color:str = "Black", name:str = "ball"):
        self.Width = width;
        self.Height = height;
        self.Color = color;
        super().__init__(position = position, velocity = velocity, appearance = RG_App_Rectangle(RG_Size(self.Width,self.Height),self.Color), name=self.Name);
        pass;
    
    pass;

class RG_Label(RG_Sprite):
    
    def __init__(self, text = "Label Text", position: RG_Position2D = RG_Position2D(), velocity: RG_Velocity2D = RG_Velocity2D(),fontType = "times", fontColor = "Black", fontSize = 12, offset = RG_Vector2D(), color = None, name: str = "Label") -> None:
        super().__init__( position=position, velocity=velocity, appearance=RG_App_Label( text = text,fontType = fontType, color = self.Color, fontColor = fontColor, fontSize = fontSize, offset = offset), name=name)
#self.canvas.itemcongig(mytext, text="text has changed!")
'''