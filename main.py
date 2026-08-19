beam_length=float(input("enter beam length: "))
material=input(("enter beam material steel/wood/aluminum: "))
load=float(input(("enter load weight (Newtons): ")))
position=float(input(("enter load position (meters from left end): ")))
if material == "steel":
    E=200000000000
elif material == "wood":
    E=11000000000
elif material == "aluminum":
    E=69000000000
else:
    print("try to enter the material again")
    exit()
if beam_length<position:
    print("position cannot be bigger than beam")
    exit()
deflection=(load*position*(beam_length-position)*(beam_length+(beam_length-position)))/(6 * E * 0.000008 * beam_length)
print(f"deflection: {deflection*1000} mm")
import matplotlib.pyplot as plt
import numpy as np
a = position
b = beam_length - position
x_values = np.linspace(0, beam_length, 200)
deflections = []

for x in x_values:
    if x <= a:
        y = (load * b * x * (beam_length**2 - b**2 - x**2)) / (6 * E * 0.000008 * beam_length)
    else:
        y = (load * a * (beam_length - x) * (2*beam_length*x - a**2 - x**2)) / (6 * E * 0.000008 * beam_length)
    deflections.append(-y)

plt.plot(x_values, deflections)
plt.axhline(0, color="black")
plt.title("Beam Deflection Curve")
plt.xlabel("Position along beam (m)")
plt.ylabel("Deflection (m)")
plt.grid(True)
plt.savefig("deflection_curve.png")
print("Graph saved as deflection_curve.png")
