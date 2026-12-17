# Name: Lucian Bragagiu
# Assignment: Code Grade Analyzer
# Reflection: I initially struggled with figuring out whether to use or/and in certain situations, and placing the averages into a range, which later helped when placing each of the averages into a grade range and cleaning the code up. 
# I had the code FIRST check and see if its lower then 0, and making the code be clean by using or instead of doing a bunch of if/else statements.
# I then used <= to skim through the inputted grades to locate the lowest grade down to ONE of the inputs/test scores. Three If statements in total, two for Y, one for N, the rest was elif and one else which helped cover other conditions. 
# Three things I learned:
# 1. Or/And
# 2. Better handling of if/elif/else
# 3. Placing averages into a range or a certain grade

# User Input

iNameInputLB = input ("Name of person that we are calculating the grades for: ")

iTestOneLB = int(input ("Test One: "))
iTestTwoLB = int(input ("Test Two: "))
iTestThreeLB = int(input ("Test Three: "))
iTestFourLB = int(input ("Test Four: "))

if iTestOneLB < 0 or iTestTwoLB < 0 or iTestThreeLB < 0 or iTestFourLB < 0:
    print("Test Scores must be higher then 0.")
    raise SystemExit

# For determining lowest grade.

iPromptLB = input("Should the lowest grade be dropped? (Y/N) ")

if iPromptLB != "Y" and iPromptLB != "N":
    print ("Enter Y or N to drop the lowest grade.")
    raise SystemExit

# Averages and locating the lowest grade

if iPromptLB == "Y":
    if iTestOneLB <= iTestTwoLB and iTestOneLB <= iTestThreeLB and iTestOneLB <= iTestFourLB:
        iAverageLB = (iTestTwoLB + iTestThreeLB + iTestFourLB) / 3
    elif iTestTwoLB <= iTestOneLB and iTestTwoLB <= iTestThreeLB and iTestTwoLB <= iTestFourLB:
        iAverageLB = (iTestOneLB + iTestThreeLB + iTestFourLB) / 3
    elif iTestThreeLB <= iTestOneLB and iTestThreeLB <= iTestTwoLB and iTestThreeLB <= iTestFourLB:
        iAverageLB = (iTestOneLB + iTestTwoLB + iTestThreeLB) / 3
    elif iTestFourLB <= iTestOneLB and iTestFourLB <= iTestTwoLB and iTestFourLB <= iTestThreeLB:
        iAverageLB = (iTestOneLB + iTestTwoLB + iTestFourLB) / 3
    else:
        iAverageLB = (iTestOneLB + iTestTwoLB + iTestThreeLB + iTestFourLB) / 4

if iPromptLB == "N":
    iAverageLB = (iTestOneLB + iTestTwoLB + iTestThreeLB + iTestFourLB) / 4

# Determining Letter Grade

if iAverageLB >= 97:
    iGradeLB = ("A+")
elif iAverageLB >= 94:
    iGradeLB = ("A")
elif iAverageLB >= 90:
    iGradeLB = ("A-")
elif iAverageLB >= 87:
    iGradeLB = ("B+")
elif iAverageLB >= 84:
    iGradeLB = ("B")
elif iAverageLB >= 80:
    iGradeLB = ("B-")
elif iAverageLB >= 77:
    iGradeLB = ("C+")
elif iAverageLB >= 74:
    iGradeLB = ("C")
elif iAverageLB >= 70:
    iGradeLB = ("C-")
elif iAverageLB >= 67:
    iGradeLB = ("D+")
elif iAverageLB >= 64:
    iGradeLB = ("D")
elif iAverageLB >= 60:
    iGradeLB = ("D-")
else:
    iGradeLB = ("F")

print (iNameInputLB, iAverageLB, iGradeLB)

