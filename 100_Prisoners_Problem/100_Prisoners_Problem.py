import random

n = 50      # Prisoner Number
k = 25    # Prisoner Attempts
numTrial = 1000  # Number of Trials 

def projectedFrequency(n, k):
    Pnk = 0
    
    while k < n:
        Pnk += ( 1/( k+1 ) )
        k+=1
    
    proj_F = 1-Pnk
    
    return proj_F

def trial(n, k, keyBoxes):
    
    random.shuffle(keyBoxes)
    
    for prisoner_num in range(n): # for each prisoner

        nextKey = prisoner_num+1
        succ = False
        
        for attempt in range(k): # for each attempt
            nextKey = keyBoxes[nextKey-1]
            
            if nextKey == prisoner_num+1:
                succ = True
                break # Once you find it get out of the attempt for loop
                
        if not succ: # If one prisoner fails
            return 0 # They all fail. End the function
    
    return 1

def runExperiment(n, k, numTrials):
    print("Projected Frequency: " + str(projectedFrequency(n, k)))
    
    keyBoxes = []
    for i in range(n):
        keyBoxes.append(i+1)
    
    successfulTrials = 0
    for i in range(numTrials):
        successfulTrials += trial(n, k, keyBoxes) #trial returns 1 if successful, 0 if not
    
    print("Successful Trials: " + str(successfulTrials))
    print("Total Trials: " + str(numTrials))
    print("Relative Frequency: " + str(successfulTrials/numTrials))
        
runExperiment(n, k, numTrial)
