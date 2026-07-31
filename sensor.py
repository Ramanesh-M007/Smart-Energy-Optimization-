
import random
import time
from datetime import datetime
from zoneinfo import ZoneInfo

def_AC_on_min = -2.0
def_AC_on_max = 0.5
def_AC_off_min = -0.5
def_AC_off_max = 2.0

class sensor_simulation:
    
    def __init__(self):
        self.temp_init = 28.0
        
        
    def get_temperature(self,t):
        p_temp = random.uniform(18.0,40.0)
        if(t==0):
            print(p_temp)
            l = random.uniform(def_AC_off_min,def_AC_off_max)
            k = "{:.2f}".format(l)
            p_temp+=float(k)
            if(p_temp < 18.0):
                p_temp=18.0
            elif(p_temp >40.0):
                p_temp=40.0
            
        else:
            print(p_temp)
            m = random.uniform(def_AC_on_min,def_AC_on_max)
            n = "{:.2f}".format(m)
            p_temp+=float(n)
            if(p_temp < 18.0):
                p_temp=18.0
            elif(p_temp >40.0):
                p_temp=40.0
        return p_temp
    
    def get_Humidity(self):
        q_hum = random.uniform(30.0,90.0)
        return q_hum
        
    def get_Occupancy(self):
        p=[1,0]
        Occ = random.choices(p,weights=(7,3))
        return Occ
    
    def get_time(self):
        india_time = datetime.now(ZoneInfo("Asia/Kolkata"))
        q = india_time.strftime("%H")
        return q
    
    def ac_state(self):
        return self
    
    def get_data(self,t):
        temp=self.get_temperature(t)
        humi=self.get_Humidity()
        Occup=self.get_Occupancy()
        time=self.get_time()
        
        return temp,humi,Occup,time
        


