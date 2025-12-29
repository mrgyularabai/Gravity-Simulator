#Imports
#from .MainWin import RG_MainWindow
from .SDL.Reference import ref
from .GFX import*
from .SDL.Math import*
from multiprocessing import Process

#MainScr class
class RG_Script:
    Activated = False;
    Velocity:RG_Velocity2D = RG_Velocity2D(0,0);
    Position:RG_Position2D = RG_Position2D(0,0);
    PositionF:RG_Position2D = RG_Position2D(0,0);
    Name:str = "Script";
    _id = 0;
    rending = True;
    
    def __init__(self,mainScript, position:RG_Position2D = RG_Position2D(0,0), velocity:RG_Velocity2D = RG_Velocity2D(0,0), appearance:RG_AppearanceType = None, name:str = "Script") -> None:
        self.Before();
        self.Position = position;
        self.PositionF = RG_Position2D(self.Position.X, self.Position.Y);
        self.Velocity = velocity;
        self.Name = name;
        self.MainScript = mainScript;
        self.MainWindow = self.MainScript.MainWindow;
        if(appearance == None): self.Appearance = RG_App_Shape(self.MainWindow.Screen)
        else: self.Appearance = appearance;
        self.ScreenWidth = self.MainWindow.WindowWidth;
        self.ScreenHeight = self.MainWindow.WindowHeight;
        self.MainPhysics = self.MainScript.MainPhysics;
        self.Appearance.CreateGraphics(self.Position)
        self.Start();
        self.Activate()
        pass;
    
    def __del__(self):
        self.Appearance.DeleteGraphics()
        self.Deactivate()
        pass;
    
    def MoveTo(self,x,y):
        self.Position.X = x;
        self.Position.Y = y;
        self.PositionF.X = x;
        self.PositionF.Y = y;
        self.Appearance.MoveTo(x,y)
        pass;
    
    def Activate(self):
        self.Activated = True;
        self.Appearance.Show();
        self.MainWindow.Add(self);
        self.MainPhysics.Add(self);
        pass;
    
    def Deactivate(self):
        self.Activated = False;
        self.MainPhysics.Remove(self);
        self.Appearance.Hide();
        self.MainWindow.Remove(self);
        self.rending = False;
        pass;
    
    
    # ----------------------------------
    #          Bounce:
    # ----------------------------------
    
    def Bounce(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        if(pos.X < 1 ): 
            self.Position.X += 1 - pos.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.X + self.Appearance.Dimensions.Width >=  self.ScreenWidth): 
            self.Position.X += (self.ScreenWidth - self.Appearance.Dimensions.Width)-1-pos.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.Y < 1): 
            self.Position.Y += 1 - pos.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        if( self.Appearance.Dimensions.Height + pos.Y >=  self.ScreenHeight): 
            self.Position.Y += (self.ScreenHeight - self.Appearance.Dimensions.Height)-1-pos.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        return bounced;
    
    # axial bounce
    def BounceY(self):
        pos = self.Position + self.Appearance.OffSet;
        bounced = False;
        
        if(pos.Y < 0): 
            self.Position.Y = self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.Height): 
            self.Position.Y = self.ScreenHeight + self.Appearance.Dimensions.Height + self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;
        
        return bounced;
    
    def BounceX(self):
        pos = self.Position+ self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X < 0 ): 
            self.Position.X = self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.Width): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.Width + self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;
        
        return bounced;
    
    # sides bounce
    def BounceRight(self):
        pos = self.Position + self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.Width): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.Width + self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        
        return bounced;
    
    def BounceLeft(self):
        
        pos = self.Position + self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X < 0 ): 
            self.Position.X = self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        
        return bounced;
    
    def BounceBottom(self):
        pos = self.Position + self.Appearance.OffSet;
        bounced = False;

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.Height): 
            self.Position.Y = self.ScreenHeight - self.Appearance.Dimensions.Height + self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        
        return bounced;
    
    def BounceTop(self):
        pos = self.Position + self.Appearance.OffSet;
        bounced = False;
        
        if(pos.Y < 0): 
            self.Position.Y = self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;
            
        
        return bounced;
    
    
    def Before(self):
        pass;
    
    def Start(self):
        pass;
    
    def Tick(self,deltaTime):
        vel =  self.Velocity*deltaTime;
        self.Position.Move(vel);
        self.PhysicsTick(self.MainPhysics.GetDeltaTime())
        self.MoveTo(self.Position.X,self.Position.Y)
        pass;
    
    def PhysicsTick(self,deltaTime):
        pass;
            
    def Render(self):
        pass;
    
    pass;

class RG_Circle(RG_Script):

    def __init__(self, mainScript, position: RG_Position2D = RG_Position2D(), velocity: RG_Velocity2D = RG_Velocity2D(), radius:float = 25, OffSet:RG_Vector2D = RG_Vector2D(25,25), color:str = "Black", name: str = "Circle" ) -> None:
        super().__init__(mainScript, position=position, velocity=velocity, appearance=RG_App_Circle(mainScript.MainWindow.Screen, radius, color,OffSet ), name=name)
        
class RG_Ellipse(RG_Script):

    def __init__(self, mainScript, position: RG_Position2D = RG_Position2D(), velocity: RG_Velocity2D = RG_Velocity2D(), radiusX:float = 50, radiusY:float = 50, color:str = "Black", name: str = "Circle" ) -> None:
        super().__init__(mainScript, position=position, velocity=velocity, appearance=Rg_App_Ellipse(mainScript.MainWindow.Screen, radiusX, radiusY, color ), name=name)

class RG_Rectangle(RG_Script):

    def __init__(self, mainScript, position: RG_Position2D = RG_Position2D(), velocity: RG_Velocity2D = RG_Velocity2D(), width:float = 100, height:float = 100, color:str = "Black", name: str = "Circle" ) -> None:
        super().__init__(mainScript, position=position, velocity=velocity, appearance=RG_App_Rectangle(mainScript.MainWindow.Screen, RG_Size(width, height), color ), name=name)

class RG_Label(RG_Script):

    def __init__(self, mainScript, position: RG_Position2D = RG_Position2D(), velocity: RG_Velocity2D = RG_Velocity2D(), text:str = "Label", font:str = "Times", textSize:str = "20", textColor:str = "Black", bgColor:str = None, name: str = "Circle" ) -> None:
        super().__init__(mainScript, position=position, velocity=velocity, appearance=RG_App_Label(mainScript.MainWindow.Screen,text,bgColor,font,textSize,textColor), name=name)