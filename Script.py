from RGame.Script import RG_Script;
from RGame.SDL import*
from RGame.GFX import*
from decimal import Decimal

class Star(RG_Script):
    
    def Start(self):
        self.mass = self.Appearance.Dimensions.Radius*self.Appearance.Dimensions.Radius;
    
    def PhysicsTick(self, deltaTime):
        try:
            if(self.mass == 0): 
                self.__del__()
                return
            for obj in self.MainScript.Objects:
                if(obj is self):return;
                displacement = self.Position.VectorTo(obj.Position)
                if(displacement.GetLength() < (self.Appearance.Dimensions.Radius+obj.Appearance.Dimensions.Radius)):
                    self.mass += obj.mass;
                    obj.mass = 0;
                    obj.Appearance.Render()
                    del obj
                    continue;
                if(displacement.GetLength() == 0):return
                gravity = self.GetGravity(self.mass,obj.mass,displacement,self.MainScript.G)
                displacement /= self.mass;
                obj.Velocity -= displacement*deltaTime
        except:
            print("did :(")
            pass
    
    def GetGravity(self,mass,mass2,dist:RG_Vector2D,G):
        length = (Decimal(mass)*Decimal(mass2)*Decimal(G))/Decimal(dist.GetLength())
        dist.SetLength(length)
        return dist;
      
    def Render(self):
        rad = math.sqrt(self.mass/Decimal(math.pi))*3;
        if(self.Appearance.Dimensions.Radius != rad):
            self.Appearance.Dimensions.Radius = rad
            self.Appearance.OffSet = RG_Vector2D(rad,rad)
            self.Appearance.Render()
        pass
       
class Planet(RG_Script):
    
    def Start(self):
        self.mass = self.Appearance.Dimensions.Radius*self.Appearance.Dimensions.Radius;
    
    def PhysicsTick(self, deltaTime):
        try:
            if(self.mass == 0): 
                self.__del__()
                return
            for obj in self.MainScript.Objects:
                if(obj is self):return;
                displacement = self.Position.VectorTo(obj.Position)
                if(displacement.GetLength() < (self.Appearance.Dimensions.Radius+obj.Appearance.Dimensions.Radius)):
                    if(obj.mass > self.mass):
                        obj.mass += self.mass
                        self.__del__()
                        return;
                    self.mass += obj.mass;
                    obj.mass = 0;
                    return;
                if(displacement.GetLength() == 0):return
                gravity = self.GetGravity(self.mass,obj.mass,displacement,self.MainScript.G)
                displacement /= self.mass;
                self.Velocity += displacement*deltaTime
                self.Bounce()
        except:
            print("did :(")
            pass
    
    def GetGravity(self,mass,mass2,dist:RG_Vector2D,G):
        length = (Decimal(mass)*Decimal(mass2)*Decimal(G))/Decimal(dist.GetLength())
        dist.SetLength(length)
        return dist;
      
    def Render(self):
        rad = math.sqrt(self.mass/Decimal(math.pi))*3;
        if(self.Appearance.Dimensions.Radius != rad):
            self.Appearance.Dimensions.Radius = rad
            self.Appearance.OffSet = RG_Vector2D(rad,rad)
            self.Appearance.Render()
        pass
        
    pass;
