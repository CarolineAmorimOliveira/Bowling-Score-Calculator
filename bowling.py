def getInput():
    scores = [] # list basics -> zybook 3.2
    score = int(input("Please enter a bowling score (-1 to exit): ")) # priming read
    while score != -1: # sentinel value is -1
        while score < 0 or score > 300: # inner loop; keep getting scores until score is valid
            score = int(input("Please enter a VALID score (0 through 300): "))
        scores.append(score)
        print("Score " + str(score) + " accepted.")
        score = int(input("Please enter another score (-1 to exit): ")) # repeating read
    return scores

def calculateAverage(scores):
    average = sum(scores) / len(scores) # Intro 3.2.1
    return average

def displayResults(scores, average):
    print("You bowled the following scores: ")
    for s in scores:
        print(str(s))
    print("Your bowling average is {:.0f}".format(average))
    

bowlingScores = getInput()
average = calculateAverage(bowlingScores)
displayResults(bowlingScores, average)