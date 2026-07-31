

def_buffer = 1.5
def_low_threshold = 26.0 - 1.5
def_high_threshold = 26.0 + 1.5

def_start_time = 6
def_end_time = 22


class decision_engine:
    def __init__(self):
        self.ac_state=0
        
    def decide(self,temp,hum,occ,time,energy):
        if((int(time) >= def_start_time and int(time) < def_end_time)):
            
            if(int(occ)==1):

                if(temp > def_high_threshold or (temp>def_low_threshold and temp<def_high_threshold)):
                    self.ac_state=1
                    energy+=2.0
                    k="Reason : TRUE -> AC ON"
                    return self.ac_state,energy,k
                elif(temp < def_low_threshold or (temp>def_low_threshold and temp<def_high_threshold)):
                    self.ac_state=0
                    energy+=0.1
                    l="Reason : False  -> AC OFF"
                    return self.ac_state,energy,l
            
            else:
                self.ac_state=0
                c="Reason : No Occupation -> AC OFF"
                return self.ac_state,energy,c
                
        else:
            self.ac_state=0
            b="Reason : Time above 10 and below 6 -> AC OFF"
            return self.ac_state,energy,b



                        
                    
            
            
            
        