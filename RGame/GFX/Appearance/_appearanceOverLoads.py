from ...SDL.Math import*;
from ..Size import*
from tkinter import*;
from ._appearance import*;
import os 

#----------------------------------
#----------------------------------
#            Appearance
#----------------------------------
#----------------------------------        

class RG_App_Label(RG_AppearanceType):
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Color:str = None
    FontColor:str = "Black";
    FontSize:int = 12;
    Text:str = "Label Text";
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self,screen:Canvas, text = "Label Text", fontType = "times", fontSize:int = 12, fontColor:str = "Black", offset:RG_Vector2D = RG_Vector2D(0,0)) -> None:
        self._screen = screen;
        self.FontSize = fontSize;
        self.Color = fontColor;
        self.OffSet = offset;
        self.Text = text
        self.FontType = fontType;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Label: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Text: " + str(self.Text) + ", FontColor: " + str(self.FontColor) + ")";
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    
    def MoveTo(self, x, y):
        self._screen.moveto(self._canvasID, int(x-self.OffSet.X), (int(self._screen.winfo_height()-y+self.OffSet.Y)));
    
    def _createGfx(self, spritePosition:RG_Position2D):
        
        absolutePosition = spritePosition + self.OffSet;
        try:
            if(self.Color == None):
                ID = self._screen.create_text(
                    absolutePosition.X, self._screen.winfo_height()-absolutePosition.Y, 
                    font=str(self.FontType) + " " + str(self.FontSize),
                    text= self.Text
                    );
            else:
                ID = self._screen.create_text(
                    absolutePosition.X, self._screen.winfo_height()-absolutePosition.Y, 
                    fill=self.Color,
                    font=str(self.FontType) + " " + str(self.FontSize),
                    text= self.Text
                    )
        except Exception as e:
            print(e)
        return ID;
    
    def _configureGfx(self):
        self._screen.itemconfigure(self._canvasID,
                    fill=self.Color,
                    font=str(self.FontType) + " " + str(self.FontSize),
                    text= self.Text)
        pass;
    
    pass;

class RG_App_Shape(RG_AppearanceType):
    
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Color:str = "Black";
    Dimensions:RG_Size = RG_Size(50,50);
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self,screen:Canvas, dimensions:RG_Size  = RG_Size(50,50), color:str = "Black", offset:RG_Vector2D = RG_Vector2D(0,0)) -> None:
        self.Dimensions = dimensions;
        self.Color = color;
        self.OffSet = offset;
        self._screen = screen;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGfx(self, spritePosition:RG_Position2D):
        
        absolutePosition = spritePosition + self.OffSet;
        ID = self._screen.create_rectangle(
            absolutePosition.X, self._screen.winfo_height()-absolutePosition.Y, 
            absolutePosition.X + self.Dimensions.Width, (self._screen.winfo_height()-absolutePosition.Y) - self.Dimensions.Height,
            fill=self.Color
            );
        return ID;
    
    def _configureGfx(self):
        pos = self._screen.coords(self._canvasID)
        
        self._screen.coords(self._canvasID,
            pos[0],pos[1],
            pos[0] + float(self.Dimensions.Width), pos[1] + float(self.Dimensions.Height))
        
        self._screen.itemconfigure(self._canvasID,
            fill=self.Color)
        pass;
        
    pass;
    
class RG_App_Rectangle(RG_App_Shape):
    pass;

class Rg_App_Ellipse(RG_App_Shape):
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self,screen:Canvas, radiusX:float = 0.0, radiusY:float = 0.0, color: str = "Black", offset: RG_Vector2D = RG_Vector2D()) -> None:
        super().__init__(screen, RG_SizeEllipse(radiusX,radiusY), color=color, offset=offset);
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";

    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGfx(self, spritePosition: RG_Position2D) -> str:
        absolutePosition = spritePosition + self.OffSet;
        ID = self._screen.create_oval(
            absolutePosition.X, (self._screen.winfo_height()-absolutePosition.Y), 
            absolutePosition.X + Decimal(self.Dimensions.Width), (self._screen.winfo_height()-absolutePosition.Y) - Decimal(self.Dimensions.Width),
            fill=self.Color
            );
        return ID;
    
    def _configureGfx(self):
        pos = self._screen.coords(self._canvasID)
        
        self._screen.coords(self._canvasID,
            pos[0],pos[1],
            pos[0] + float(self.Dimensions.Width), pos[1] + float(self.Dimensions.Height),)
        
        self._screen.itemconfigure(self._canvasID,
            fill=self.Color)
        pass;
    
    pass;
    
class RG_App_Circle(Rg_App_Ellipse):
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self,screen:Canvas, radius:float = 0.0, color: str = "Black", offset: RG_Vector2D = RG_Vector2D()) -> None:
        super().__init__(screen, radius,radius, color=color, offset=offset);
        self.Dimensions = RG_SizeCircle(radius)
        pass;
    
    pass;


class RG_App_Shader(RG_AppearanceType):
    def __init__(self,screen:Canvas, fileLocation:str = "RGame\\RGamePic.png", offset: RG_Vector2D = RG_Vector2D()) -> None:
        if(not os.path.exists(fileLocation)): raise FileExistsError(f"Picture {fileLocation} doesn't exist.");
        self.Location = fileLocation;
        self.OffSet = offset;
        self._screen = screen;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shader: (ShaderID: " + str(self._canvasID) + ", File Location: " + str(self.Location) + ", OffSet: " + str(self.OffSet) + ")";

    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGfx(self, spritePosition: RG_Position2D) -> str:
        absolutePosition = spritePosition + self.OffSet;
        self.Image = PhotoImage(file = self.Location)
        ID = self._screen.create_image(
            absolutePosition.X, (self._screen.winfo_height()-absolutePosition.Y),
            image=self.Image
            );
        return ID;
    
    def _configureGfx(self):
        
        self._screen.itemconfigure(self._canvasID,
            image=self.Image)
        pass;
    
    pass;