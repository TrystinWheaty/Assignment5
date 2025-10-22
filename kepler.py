import math

print("Mars")

#Variables for Mars
e = 0.0944
#The dates are 122289 days apart + 19 hours + 20 minutes if we start at midnight on 6th August. I subtracted the 178 full rotations to only get the angle between the two.
t_tau = ( 90.22 * 24 * 60 * 60 ) + (19 * 60 * 60) + (20 * 60)
#Mars' orbit is 696.51 days
T = 686.51 * 24 * 60 * 60
M  = (( 2 * math.pi ) * (t_tau)) / T

#Function Defs
def Kepler(E):
    y = E - ( e * math.sin(E) ) - M
    return y

def true_anomaly(E):
    v = 2 * math.atan(math.sqrt((1+e)/(1-e)) * math.tan(E/2))
    return v

#Bisection Theorem For Kepler Equation
A = float(input("Guess 1:"))
B = float(input("Guess 2:"))
tol = float(input("Define Tolerance:"))
C = 100000

test = Kepler(A)* Kepler(B)

if test < 0:
    while abs(Kepler(C)) > tol:
        C = (A + B) / 2
        if  Kepler(A) * Kepler(C) <0:
            B = C
        else:
            A = C
    print("E value:",C)
else:
    print("Bad Guess :(")

print("True anomaly (v): ",true_anomaly(C))


#Repeating the process for Asteroid Donaldjohanson
print("Asteroid Donaldjohanson")

#Variables for Asteroid
e = 0.1876
#The dates are 138 days apart
t_tau = 138 * 24 * 60 * 60 
#The asteroid's orbit is 1345 days
T = 1345 * 24 * 60 * 60

#Bisection Theorem For Kepler Equation
A = float(input("Guess 1:"))
B = float(input("Guess 2:"))
tol = float(input("Define Tolerance:"))
C = 100000

test = Kepler(A)* Kepler(B)

if test < 0:
    while abs(Kepler(C)) > tol:
        C = (A + B) / 2
        if  Kepler(A) * Kepler(C) <0:
            B = C
        else:
            A = C
    print("E value:",C)
else:
    print("Bad Guess :(")

print("True anomaly (v): ",true_anomaly(C))



