from threading import Thread;
import time
from ..SDL.Time import Pause, PauseInit;

class RG_MainPhysics:
    ReferenceKeeper = [];
    num = 0;
    
    def __init__(self, mainScriptTick, interval, name) -> None:
        self.MainScriptTick = mainScriptTick;
        self.interr = interval;
        pass;
    
    def Start(self):
        self.PyThread = Thread(target=self.doStart);
        self.PyThread.start();
        pass;
    
    def doStart(self):
        self.run = True;
        self.counter = 0;
        self.MainScriptTick (-1,"__init")
        self.tim = time.perf_counter_ns();
        self.MainScriptTick (-1,"__timer")
        waitlim = time.perf_counter_ns() - self.tim;
        self.tim = time.perf_counter_ns();
        PauseInit()
        while True:
            self.counter += 1;
            timest = time.perf_counter_ns();
            
            self.MainScriptTick(self.GetDeltaTime(),"tester")
            
            for obj in self.ReferenceKeeper:
                obj(self.GetDeltaTime())
                pass;
            
            if(self.interr > waitlim/1000000000) : Pause(self.interr)
            
            self.tim = timest;
            
            pass;
            
        #self.C_Physics.CRG_Physics_Start(self.Tis);
        pass;
    
    def End(self):
        self.run = False;
        pass;
    
    def Add(self, script):
        self.ReferenceKeeper.append(script.Tick)
        pass;
    
    def Remove(self, script):
        if(len(self.ReferenceKeeper) == 0): return;
        self.ReferenceKeeper.remove(script.Tick)
        pass;
    
    def Exists(self, script) -> bool:
        return 0 < self.ReferenceKeeper.count(script.PhysicsTick)
    
    @property
    def Interval(self):
        return self.interr;
    
    @Interval.setter
    def Interval(self,newValue):
        self.interr = newValue
        pass;
        
    
    def Running(self):
        return self.run;
    
    def GetCounter(self):
        return self.counter;
    
    def GetDeltaTime(self):
        if(self.interr == 0): return time.perf_counter_ns()-self.tim
        return (time.perf_counter_ns()-self.tim)/(self.interr*1000000000);
    
    pass;
