# Imports for math
import random
import numpy as np

# Imports for plotting
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
from matplotlib.collections import PatchCollection

# Imports for the GUI 
from tkinter import Tk, Button, Label, Entry
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

#---------------#
### CONSTANTS ###
#---------------#

### Learned how to use np.linspace to create a circle in pyplot through this source:
### https://medium.com/@nutanbhogendrasharma/draw-circle-diameter-radius-arc-and-segment-using-python-matplotlib-module-343705417622

THETA = np.linspace( 0 , 2 * np.pi , 360 )  # 360 angles in radians
RADIUS = .5                                 # Pond radius
X = RADIUS * np.cos(THETA)                  # X values for the pond circle
Y = RADIUS * np.sin(THETA)                  # Y values for the pond circle


#-----------------#
### TRIAL CLASS ###
#-----------------#
class DuckPondTrial:
    # CONSTRUCTOR
    def __init__(self, duckNum, degrees, trialNum):
        # Not modified throughout the experiment
        self.duckNum = duckNum      # >1 Ducks, INTs
        self.degrees = degrees      # 0-180 Degrees, INTs only
        self.trialNum = trialNum    # >1, INTs only
        
        # Modified after each trial of the experiment
        self.duckList = []                          # Holds list of ducks as degrees 
        self.totalSucc = 0                          # Total Trial Successes
        self.totalTrial = 0                         # Number of Trials
        self.D_FIGURE, self.D_AXES = plt.subplots() # Axes & Figure of the plot via matplotlib
    
    # SETTERS
    def update_degrees(self, new_val):
        self.degrees = new_val
    def update_ducknum(self, new_val):
        self.duckNum = new_val
    def update_trialnum(self, new_val):
        self.trialNum = new_val
        
    # CLEAR EXPERIMENTAL VALUES
    def clear(self):
        self.totalSucc = 0
        self.totalTrial = 0
        self.D_AXES.cla()
    
    # RUN EXPERIMENT
    def runEx(self):
        self.clear()
        ### Calculate & Display the projected frequency for fun
        # Formula is: duckNumber(degree/360)^(duckNumber-1)
        projFreq = self.duckNum * ((self.degrees/360)**(self.duckNum - 1))
        lbl_PJFQ.config(text = "{:.5}".format(projFreq)) # 5 decimal place precision
        
        for i in range(self.trialNum): # Runs the trial trialNum times
            self.resetCircle()
            self.duckList = []
            
            ### START BY PLACING THE DUCKS ###
            self.placeDucks()
            
            ### NEXT DRAW THE LINE & CALCULATE ###
            self.trial()
            
            ### UPDATE GUI LABELS ###
            # This isn't best practices since it is grabbing the labels by variable names defined in main.
            # I could make the gui its own class and have the two classes interact in a more stable/scalable way,
            # however this works well enough for the project at hand.           
            lbl_TOTtrial.config(text = self.totalTrial)
            lbl_TOTsucc.config(text = self.totalSucc)
            if self.totalSucc == 0 : lbl_RFQ.config(text = 0) # Otherwise displays as a very low scientific number
            else: lbl_RFQ.config(text = "{:.5}".format(self.totalSucc/self.totalTrial)) # 5 decimal place precision
            
            ### UPDATE THE CANVAS ###
            self.D_FIGURE.canvas.draw()
            self.D_FIGURE.canvas.flush_events()
            #time.sleep(0.01) # Great to slow down for smaller trial numbers, but disabled for speed of recording purposes

           
            
              
    # REDRAWS POND CIRCLE
    def resetCircle(self):
        self.D_AXES.cla()           # Clear D_AXES
        self.D_AXES.plot(X,Y)       # Draw Pond
        self.D_AXES.set_aspect(1)   # Make the Pond conform to a 1x1 ratio
        plt.show()
        
    # GENERATE AND PLACE DUCKS RANDOMLY   
    def placeDucks(self):
        for i in range(self.duckNum):
            while True:
                x = random.random()
                y = random.random()
                
                # Generates random co-ords until they end up inside the circle
                if ((x-RADIUS)**2 + (y-RADIUS)**2 < RADIUS**2):
                    x = x-.5
                    y = y-.5
                    
                    # Also get theta of the line from point to origin 
                    if y == 0:
                        if x == 0: # Nearly impossible, but accounted for in trial() method
                            deg = -1.0 # The origin, treated as in all possible wedges in trial() method
                        if x > 0:
                            deg = 90.0
                        else:
                            deg = 180.0
                    elif y > 0:
                        if x > 0:   ## Quadrant I
                            deg = (np.arctan(y/x)/np.pi*180)
                        else:       ## Quadrant II
                            deg = (np.arctan(y/x)/np.pi*180)+180
                    else: # y < 0
                        if x > 0:   ## Quadrant IV
                            deg = (np.arctan(y/x)/np.pi*180)+360
                        else:       ## Quadrant III
                            deg = (np.arctan(y/x)/np.pi*180)+180
                    
                    
                    self.duckList.append(deg)
                    self.D_AXES.plot(x,y,'o')
                    break 
            
    # CHECK THE DEGREES AND DRAW WEDGE IF SUCCESS  
    def trial(self):
        self.totalTrial += 1  
        minDeg = 0
        maxDeg = 0
        duckCount = 0
        
        succ = False
        
        for leadDuck in self.duckList: # For every duck generated
            duckCount = 0
            
            minDeg = leadDuck               # Min degree = duck's degree

            maxDeg = leadDuck + self.degrees # Max degree = duck's degree + trial degree
                                                # If all ducks are in this wedge, then the trial is a success

            if maxDeg > 360: # Handles the 360 deg/0 deg boundary
                maxDeg -= 360
                for fDuck in self.duckList:
                    if (fDuck >= minDeg and fDuck <= 360) or (fDuck >= 0 and fDuck <= maxDeg):
                        duckCount += 1
                    elif fDuck == -1.0: # Represents duck @ origin, will always be in a wedge
                        duckCount += 1
            else:
                for fDuck in self.duckList:
                    if fDuck >= minDeg and fDuck <= maxDeg:
                        duckCount += 1
                    elif fDuck == -1.0: # Represents duck @ origin, will always be in a wedge
                        duckCount += 1
            
            if duckCount == len(self.duckList): # Draw Wedge
                
                patches = []
                patches.append(Wedge((0, 0), .5, minDeg, maxDeg))
                self.D_AXES.add_collection(PatchCollection(patches, alpha=0.25))
                
                canvas.draw()
                
                succ = True
                
                break # Takes the program out of the for loop early since a success was found
            
        if succ: self.totalSucc += 1 # If successful trial, increase successes
            
            

#----------------#
### GUI SET UP ###
#----------------#

### Learned how to use the tkinter library through these sources:

### Overview on windows, labels, buttons, and text entry fields
### https://www.tutorialsteacher.com/python/create-gui-using-tkinter-python

### Integrating MatPlotLib and TKinter (matPlotLib documentation)
### https://matplotlib.org/stable/gallery/user_interfaces/embedding_in_tk_sgskip.html


### SET UP WINDOW ###
window = Tk()
window.title('The Duck Pond of Probability')
window.geometry("450x450")

### INPUT GUI ###
Label(window, text="# of Ducks").place(x=10, y=320)
txtfld_dcn = Entry(window, text="Enter Duck Number", bd=4)
txtfld_dcn.place(x=80, y=320)

Label(window, text="Degrees").place(x=10, y=345)
txtfld_deg = Entry(window, text="Enter Degrees", bd=4)
txtfld_deg.place(x=80, y=345)

lbl=Label(window, text="# of Trials")
lbl.place(x=10, y=370)
txtfld_trn = Entry(window, text="Enter Trial Number", bd=4)
txtfld_trn.place(x=80, y=370)


### GUI THAT UPDTES DURING EXPERIMENT ###
Label(window, text="Total Trials: ").place(x=240, y=320)
lbl_TOTtrial=Label(window, text="0")
lbl_TOTtrial.place(x=340, y=320)

Label(window, text="Total Successes:").place(x=240, y=345)
lbl_TOTsucc=Label(window, text="0")
lbl_TOTsucc.place(x=340, y=345)

Label(window, text="Rel. Frequency:").place(x=240, y=370)
lbl_RFQ=Label(window, text="0")
lbl_RFQ.place(x=340, y=370)

Label(window, text="Proj. Frequency:").place(x=240, y=395) ## uses the formula duckNumber(degree/360)^(duckNumber-1)
lbl_PJFQ=Label(window, text="0")
lbl_PJFQ.place(x=340, y=395)

### SET UP CANVAS ###
theDuckExperiment = DuckPondTrial(2, 180, 10) # Create DuckPondTrial object
plt.ion() # Interactive mode, so figures will update on creation 
canvas = FigureCanvasTkAgg(theDuckExperiment.D_FIGURE, master = window)

theDuckExperiment.resetCircle()
canvas.draw()

canvas.get_tk_widget().place(x = 10,y = 20)


### RUN FUNCTION ###
def run(): # Uses try/catch statements to catch any inputs that cannot be cast to int
    try:
        newDucks = int(txtfld_dcn.get())
    except:
        newDucks = -1     
    try:
        newDegree = int(txtfld_deg.get())
    except:
        newDegree = -1     
    try:
        newTrials = int(txtfld_trn.get())
    except:
        newTrials = -1     
        
    if not((newDucks < 2) or (newDegree < 0 or newDegree > 180) or (newTrials < 1)):
        theDuckExperiment.update_ducknum(newDucks)
        theDuckExperiment.update_degrees(newDegree)
        theDuckExperiment.update_trialnum(newTrials)
        theDuckExperiment.runEx()
    

### RUN SIMULATION BUTTON ###
btn_RUN = Button(master = window, command = run, height = 2, width = 27, text = "Run Simulation")
btn_RUN.place(x=10,y=400)


window.resizable(False,False) # GUI is not resilient to resizing the window.

window.mainloop()