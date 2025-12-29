#Imports
#from .Physics.PhysicsPy import RG_MainPhysics
from .Physics.Physics import RG_MainPhysics
from .MainWin import RG_MainWindow
from .SDL.Reference import ref

#MainScr class
class RG_MainScript:
    
    
    def __init__(self) -> None:
        try:    
            self.Before();
        except Exception as e:
            print("In Before - before everything.\n")
            raise e;
        
        print("Main> Started  | Init ( initialization - where things get first created )")
        self.INIT();
        print("Main> Finished | Init")
        
        try:    
            self.Main();
        except Exception as e:
            print("In MainScript Main\n")
            raise e;
        
        print("Main> Started  | Start up ( where physics and rendering are first started )")
        self.Start();
        pass;
    
    def INIT(self):
        print()
        # Intervals
        # physics
        self.TickInterval =  0.05;
        print("Main\\Init> Done     | setting  -> Physics Tick Interval.")
        
        # rendering
        self.FrameRate = ref( 10 );
        print("Main\\Init> Done     | setting  -> Frame Rate.")
        
        # Managers
        # physics
        print("Main\\Init> Started  | creating -> Main Physics");
        self.MainPhysics = RG_MainPhysics(self.PhysicsTick,self.TickInterval,"Main Physics Thread");
        print("Main\\Init> Finished | creating -> Main Physics")
        
        # rendering
        print("Main\\Init> Started  | creating -> Main Window");
        self.MainWindow = RG_MainWindow(self,self.FrameRate);
        print("Main\\Init> Finished | creating -> Main Window");
        print()
    
        
        pass;
    
    def Before(self):
        pass;
    
    def Main(self):
        pass;
    
    def Start(self):
        self.MainPhysics.Interval = self.TickInterval;
        print()
        print("Main\\Start up> Starting | Main Physics Tick")
        self.MainPhysics.Start()
        print("Main\\Start up> Started  | Main Physics Tick")
        print("Main\\Start up> Starting | Main Window Rendering")
        self.MainWindow.Start()
        pass;
    
    
    def PhysicsTick(self,deltatime):
        
        pass;
    
    def Render(self):
        pass;
    
    
    pass;