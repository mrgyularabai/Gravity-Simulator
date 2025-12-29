from threading import Thread
from ctypes import*

class RG_MainPhysics:
    Tis = None
    counter = 0;
    ReferenceKeeper = {};
    
    def __init__(self, mainScriptTick, interval, name) -> None:
        
        try:
            self.C_Physics = cdll.LoadLibrary(".\\RGame\\Physics\\Physics.dll");
        except:
            raise FileNotFoundError("Physics.dll was not found by RGame. ")
        
        try: 
            self.MainScriptTick = CFUNCTYPE(None,c_double)(mainScriptTick);
            
        except:
            raise TypeError("MainScript.PhysicsTick doesn't have 3 arguments")
        
        self._plsdont = interval
        
        try:
            
            self.C_Physics.New_CRG_Physics.argtypes = [CFUNCTYPE(None,c_double),c_double,c_char_p];
            self.C_Physics.New_CRG_Physics.restype = c_void_p;
            
            self.C_Physics.Del_CRG_Physics.argtypes = [c_void_p];
            self.C_Physics.Del_CRG_Physics.restype = None;
            
            self.C_Physics.CRG_Physics_Start.argtypes = [c_void_p];
            self.C_Physics.CRG_Physics_Start.restype = None;
            
            self.C_Physics.CRG_Physics_End.argtypes = [c_void_p];
            self.C_Physics.CRG_Physics_End.restype = None;
            
            self.C_Physics.CRG_Physics_SetInterval.argtypes = [c_void_p, c_double];
            self.C_Physics.CRG_Physics_SetInterval.restype = None;
            
            self.C_Physics.CRG_Physics_Add.argtypes = [c_void_p,CFUNCTYPE(None,c_double)];
            self.C_Physics.CRG_Physics_Add.restype = None;
            
            self.C_Physics.CRG_Physics_Remove.argtypes = [c_void_p,CFUNCTYPE(None,c_double)];
            self.C_Physics.CRG_Physics_Remove.restype = None;
            
            self.C_Physics.CRG_Physics_Exists.argtypes = [c_void_p,CFUNCTYPE(None,c_double)];
            self.C_Physics.CRG_Physics_Exists.restype = c_bool;
            
            self.C_Physics.CRG_Physics_Running.argtypes = [c_void_p];
            self.C_Physics.CRG_Physics_Running.restype = c_bool;
            
            
            self.C_Physics.CRG_Physics_GetCounter.argtypes = [c_void_p];
            self.C_Physics.CRG_Physics_GetCounter.restype =  c_longlong;
            
            self.C_Physics.CRG_Physics_GetDeltaTime.argtypes = [c_void_p];
            self.C_Physics.CRG_Physics_GetDeltaTime.restype =  c_double;
            
            self.Tis = self.C_Physics.New_CRG_Physics(self.MainScriptTick,interval,c_char_p(name.encode('utf-8')));
        except Exception as e:
            raise e;
        
        pass;
    
    def __del__(self):
        if(self.Tis == None):return;
        self.End();
        self.C_Physics.Del_CRG_Physics(self.Tis);
        del self.Tis;
        del self.ReferenceKeeper;
        del self.C_Physics;
        pass;
    
    def Start(self):
        try:
            self.t = Thread(target=self.C_Physics.CRG_Physics_Start, name="PhyThread", args=(self.Tis,) )
            self.t.start()
        except Exception as e:
            print(e)
        pass;
    
    def End(self):
        self.C_Physics.CRG_Physics_End(self.Tis);
        pass;
    
    def Add(self, script):
        script._id = self.counter;
        self.counter += 1;
        self.ReferenceKeeper[script._id] = CFUNCTYPE(None,c_double)(script.Tick)
        self.C_Physics.CRG_Physics_Add(self.Tis, self.ReferenceKeeper[script._id]);
        pass;
    
    def Remove(self, script):
        self.C_Physics.CRG_Physics_Remove(self.Tis, self.ReferenceKeeper[script._id]);
        del self.ReferenceKeeper[script._id];
        pass;
    
    def Exists(self, script) -> bool:
        return script == self.ReferenceKeeper.setdefault(script)
    
    @property
    def Interval():
        pass;
    
    @Interval.setter
    def Interval(self,newValue):
        self.C_Physics.CRG_Physics_SetInterval(self.Tis,newValue);
        self._plsdont = newValue
        pass;
        
    @Interval.getter
    def Interval(self):
        return self._plsdont;
    
    def Running(self):
        return self.C_Physics.CRG_Physics_Running(self.Tis)
    
    def GetCounter(self):
        return self.C_Physics.CRG_Physics_GetCounter(self.Tis);
    
    def GetDeltaTime(self):
        return self.C_Physics.CRG_Physics_GetDeltaTime(self.Tis);
    
    pass;
