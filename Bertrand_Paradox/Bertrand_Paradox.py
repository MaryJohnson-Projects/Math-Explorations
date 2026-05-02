import random
import math

import numpy as np
import matplotlib.pyplot as plt

from tkinter import Tk, Button, Label, Entry, IntVar, Radiobutton
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# CONSTANTS
THETA = np.linspace( 0 , 2 * np.pi , 360 )  # 360 angles in radians
RADIUS = 1                                  # Circle radius
X = RADIUS * np.cos(THETA)                  # X values for the circle
Y = RADIUS * np.sin(THETA)                  # Y values for the circle

# PLT SUBPLOTS
FIGURE, AXES = plt.subplots()

# CREATE WINDOW
window = Tk()
window.title('The Bertrand Paradox')
window.geometry("450x490")

plt.ion() # Interactive mode, so figures will update on creation 
canvas = FigureCanvasTkAgg(FIGURE, master = window)
canvas.draw()
canvas.get_tk_widget().place(x = 10,y = 20)

AXES.plot(X,Y)     
AXES.set_aspect(1)


# Clears the figure so that another trial can begin
def resetCircle():
    AXES.cla()           # Clear AXES
    AXES.plot(X,Y)       # Draw Circle
    AXES.set_aspect(1)   # Make the Circle conform to a 1x1 ratio
    plt.show()

# METHOD A: Random Endpoints
# - - - - - - - - - - - - - - - -
# Randomly select 2 endpoints on the circumference of the circle and draw a
# line between them. Projected Frequency = 1/3
def randPointsA(): # Returns chord endpoints
    pointA = random.random()*(2*np.pi) # Random Point in radians
    pointB = random.random()*(2*np.pi) 
    xValues = [np.cos(pointA), np.cos(pointB)]
    yValues = [np.sin(pointA), np.sin(pointB)]
    return [xValues, yValues]

# Get the endpoints of a chord from its midpoint. Used in method B & C.
def chordFromPoint(x,y):
    if (y == 0):
        return [[x,x],[math.sqrt(1-x**2),-math.sqrt(1-x**2)]]
    else:
        k = -(x/y)
        b = y - (k*x)
        x1 = (-k*b + math.sqrt(k**2 * b**2 - (k**2 + 1)*(b**2 - 1)))/(k**2 + 1)
        x2 = (-k*b - math.sqrt(k**2 * b**2 - (k**2 + 1)*(b**2 - 1)))/(k**2 + 1)
        y1 = k*x1 + b
        y2 = k*x2 + b
        
        return [[x1,x2],[y1,y2]]
    
# METHOD B: Random Radial Point
# - - - - - - - - - - - - - - - -
# Randomly select a radius of the circle. Choose a random point on this radius
# as the chord's midpoint. Projected Frequency = 1/2
def randPointsB(): # Returns chord endpoints
    randRadian = random.random()*(2*np.pi)
    randDistance = random.random()*(RADIUS)
    
    x = randDistance*np.cos(randRadian)
    y = randDistance*np.sin(randRadian)
    
    return chordFromPoint(x,y)  

# METHOD C: Random Midpoint
# - - - - - - - - - - - - - - - -
# Randomly select a point within the circle and use it
# as the chord's midpoint. Projected Frequency = 1/4 
def randPointsC(): # Returns chord endpoints
    while True:
        x = random.random()*(RADIUS*2)
        y = random.random()*(RADIUS*2)
        
        # Generates random co-ords until they end up inside the circle
        if ((x-RADIUS)**2 + (y-RADIUS)**2 < RADIUS**2):
            x = x-RADIUS
            y = y-RADIUS
            
            return chordFromPoint(x,y)
            
# Accepts chord endpoints, determines if the length of the chord is >= sqrt 3.
# Plots the chord and returns 0 on a failure. 
# Does NOT plot the chord on a success and returns 1.     
def drawValidChord(pointValues):
    xValues = pointValues[0]
    yValues = pointValues[1]
    if (3 > (xValues[0] - xValues[1])**2 + (yValues[0] - yValues[1])**2  ):
        AXES.plot(xValues, yValues, 'ro', linestyle="solid")
        
        FIGURE.canvas.draw()
        FIGURE.canvas.flush_events()
        
        return 0;
    else: 
        return 1;

###
# GUI SET UP
###

### INPUT GUI ###
Label(window, text="# of Trials").place(x=10, y=320)
txtfld_trn = Entry(window, bd=4)
txtfld_trn.place(x=80, y=320)

label_trialinfo = Label(window, text="...")
label_trialinfo.place(x=240, y=320)

def radioSelect():
    match var.get():
        case 1:
            label_trialinfo.config(text = "- Projected Frequency: 1/3\nRandomly select 2 endpoints on the \ncircumference of the circle and draw \na line between them.", justify="left")
        case 2:
            label_trialinfo.config(text = "- Projected Frequency: 1/2\nRandomly select a radius of the circle. \nChoose a random point on this radius \nas the chord's midpoint.", justify="left")
        case 3:
            label_trialinfo.config(text = "- Projected Frequency: 1/4\nRandomly select a point within the \ncircle and use it as the chord's \nmidpoint.", justify="left")

var = IntVar()
radioA = Radiobutton(window, text="Method A: Random Endpoints", variable=var, value=1, command=radioSelect)
radioA.place(x=10, y=355)
radioB = Radiobutton(window, text="Method B: Random Radial Point", variable=var, value=2, command=radioSelect)
radioB.place(x=10, y=380)
radioC = Radiobutton(window, text="Method C: Random Midpoint", variable=var, value=3, command=radioSelect)
radioC.place(x=10, y=405)

Label(window, text="Total Trials: ").place(x=240, y=400)
lbl_TOTtrial=Label(window, text="0")
lbl_TOTtrial.place(x=340, y=400)

Label(window, text="Total Successes:").place(x=240, y=425)
lbl_TOTsucc=Label(window, text="0")
lbl_TOTsucc.place(x=340, y=425)

Label(window, text="Rel. Frequency:").place(x=240, y=450)
lbl_RFQ=Label(window, text="0")
lbl_RFQ.place(x=340, y=450)

def run():
    resetCircle()
    
    lbl_TOTtrial.config(text = 0)
    lbl_TOTsucc.config(text = 0)
    lbl_RFQ.config(text = 0)
    
    trialNum = int(txtfld_trn.get())
    match var.get():
        case 1:
            sum = 0
            for i in range(trialNum):  
                sum += drawValidChord(randPointsA())
                
                lbl_TOTtrial.config(text = (i+1))
                lbl_TOTsucc.config(text = sum)
                if sum == 0 : lbl_RFQ.config(text = 0) # Otherwise displays as a very low scientific number
                else: lbl_RFQ.config(text = "{:.5}".format(sum/(i+1))) # 5 decimal place precision

        case 2:
            sum = 0
            for i in range(trialNum):  
                sum += drawValidChord(randPointsB())
                
                lbl_TOTtrial.config(text = (i+1))
                lbl_TOTsucc.config(text = sum)
                if sum == 0 : lbl_RFQ.config(text = 0) # Otherwise displays as a very low scientific number
                else: lbl_RFQ.config(text = "{:.5}".format(sum/(i+1))) # 5 decimal place precision
                    
        case 3:
            sum = 0
            for i in range(trialNum):  
                sum += drawValidChord(randPointsC())
                
                lbl_TOTtrial.config(text = (i+1))
                lbl_TOTsucc.config(text = sum)
                if sum == 0 : lbl_RFQ.config(text = 0) # Otherwise displays as a very low scientific number
                else: lbl_RFQ.config(text = "{:.5}".format(sum/(i+1))) # 5 decimal place precision
     
    plt.show()

    
btn_RUN = Button(master = window, command = run, height = 2, width = 27, text = "Run Simulation")
btn_RUN.place(x=10,y=440)

window.mainloop()