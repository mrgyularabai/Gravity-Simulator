#imports
from Script import*
from RGame.Physics import*
from RGame.MainScr import*
from RGame.SDL import*
from RGame.GFX import*
from RGame.Script import*


class MainScript(RG_MainScript):
    
    def Main(self):
        self.MainWindow.WindowHeight = 1000
        self.MainWindow.WindowWidth = 1500
        self.MainWindow.WindowBackGround = "Black";
        self.TickInterval = 0.05
        
        self.Objects:list[Planet] = []
        self.G = 1.4
        self.stars:list[Star] = []
        self.MainWindow.Bind("1",self.add)
        self.MainWindow.Bind("Button-3",self.add2)
        self.MainWindow.Bind("w",self.w)
        self.MainWindow.Bind("a",self.a)
        self.MainWindow.Bind("s",self.s)
        self.MainWindow.Bind("d",self.d)
        self.MainWindow.Bind("Left",self.left)
        self.MainWindow.Bind("Right",self.right)

        pass;
    
    def add(self,args):
        color = RGBtoColor(RandomInt(10,255),RandomInt(10,255),RandomInt(10,255))
        circle = RG_App_Circle(self.MainWindow.Screen,color=color, radius=math.sqrt(1/Decimal(math.pi))*3)
        planet = Planet(self,name="pl", position=RG_Position2D(args.x,self.MainWindow.WindowHeight - args.y), appearance=circle)
        planet.Appearance.Render()
        self.Objects.append(planet)
    
    def add2(self,args):
        color = "orange"
        circle = RG_App_Circle(self.MainWindow.Screen,color=color, radius=math.sqrt(1000/Decimal(math.pi))*3,offset=RG_Vector2D(math.sqrt(1000/Decimal(math.pi))*3,math.sqrt(1000/Decimal(math.pi)))*3)
        star = Star(self,name="st", position=RG_Position2D(args.x,self.MainWindow.WindowHeight - args.y), appearance=circle)
        star.Appearance.Render()
        self.stars.append(star)
        
        pass;
    
    def w(self,args):
        self.Objects[-1].Velocity += RG_Vector2D(0,0.5)
        
    def s(self,args):
        self.Objects[-1].Velocity += RG_Vector2D(0,-0.5)
        
    def a(self,args):
        self.Objects[-1].Velocity += RG_Vector2D(-0.5,0)
        
    def d(self,args):
        self.Objects[-1].Velocity += RG_Vector2D(0.5,0)
        
    def left(self,args):
        self.MainPhysics.Interval += 0.01
        print(self.MainPhysics.Interval)
        
    def right(self,args):
        if(self.MainPhysics.Interval < 0.02):
            self.MainPhysics.Interval = 0.01
            return
        self.MainPhysics.Interval -= 0.01
        print(self.MainPhysics.Interval)
        
    def PhysicsTick(self, deltatime):
        pass;
    
    pass;

