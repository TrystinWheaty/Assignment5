import math
import numpy as np
from matplotlib import pyplot as pp

#Starting Variables
x_list = np.arange(-10, 10.1, 0.1)
a = 0
terms = 15
taylorseries = []
taylorlist = []
    
#Cycling Through the Derivative functions 
def derivatives(i):
    cycle = [math.sin(a), math.cos(a), -math.sin(a), -math.cos(a)]
    return cycle[i % 4]

#Repeating The taylor series calculation for each x value
for x in x_list:  
    #Terms 1-15
    for i in range(1,terms):
        term = (derivatives(i) * ((x - a) ** i )) / math.factorial(i)
        taylorseries.append(term)
           
    Sum = sum(taylorseries)
    taylorlist.append(Sum)
    
#print(taylorlist)

pp.plot(x_list,taylorlist,'r')
pp.xlabel("x value")
pp.ylabel("Taylor Series Aproximation")
pp.show()