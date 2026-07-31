
import random
import time
from sensor import sensor_simulation
from decision import decision_engine
cum_energy=0

while(1):
    s = sensor_simulation()
    a,b,c,d=s.get_data(0)
    dec = decision_engine()

    x,y,z=dec.decide(a,b,c[0],d,cum_energy)
    cum_energy=y
    print("<<<<====================================>>>>")
    print("Temperature: {:.2f} ".format(a))
    print("Humidity: {:.2f} ".format(b))
    print("Occupancy: {} ".format(c[0]))
    print("Time: {} ".format(d))
    print("Ac State: {}".format(x))
    print(z)
    print("Cummulative Energy: {:.2f}".format(y))
    time.sleep(2)