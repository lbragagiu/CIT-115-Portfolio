# Name: Lucian Bragagiu
# Assignment: Planetary Weights
# Reflection: I enjoyed finally making a project like this.
# Being able to figure out what was wrong with my code, what was working exactly, and what needed adjustments was very satisfying.
# I struggled alot with formatting though since I was trying to figure out what was or wasn't working properly. Realized quickly that I could (for now), place a format on both sections to get the intended effect.
# The first format was placed on the "Weight on Planet:" text, since it'd extend the space outwards for 30 pieces before giving the float. 
# The latter format was placed to move the decimal pieces by two spots so that the numbers didn't extend outwards, and it'd look nice and neat.
# Three things I learned:
# 1. Formatting - Aligning it nicely, and moving decimal pieces. 
# 2. How to properly handle conversions, computing them
# 3. Dividing each comments between the input, convert, computing, and output, so I can remind myself what section is intended on doing.


# Input - Asking for name and weight from user
sName = input("What is your name? ")
sWeightEnteredLB = input(("What is your weight? "))

# Converting the string asked from the input into a float.

fWeightEnteredLB = float(sWeightEnteredLB)

# Computing. The actual calculation bits.
fMercuryWeightLB = (fWeightEnteredLB * 0.38)
fVenusWeightLB = (fWeightEnteredLB * 0.91)
fMoonWeightLB = (fWeightEnteredLB * 0.165)
fMarsWeightLB = (fWeightEnteredLB * 0.38)
fJupiterWeightLB = (fWeightEnteredLB * 2.34)
fSaturnWeightLB = (fWeightEnteredLB * 0.93)
fUranusWeightLB = (fWeightEnteredLB * 0.92)
fNeptuneWeightLB = (fWeightEnteredLB * 1.12)
fPlutoWeightLB = (fWeightEnteredLB * 0.066)


# Output - Everything is aligned and looks nicely together.
print (sName + ", here are your weights on our Solar System's planets: ")
print ( format('Weight on Mercury: ','30s') + format(fMercuryWeightLB ,'.2f') )
print ( format('Weight on Venus: ','30s') + format(fVenusWeightLB ,'.2f') )
print ( format('Weight on our Moon: ','30s') + format(fMoonWeightLB ,'.2f') )
print ( format('Weight on Mars: ','30s') + format(fMarsWeightLB ,'.2f') )
print ( format('Weight on Jupiter: ','30s') + format(fJupiterWeightLB ,'.2f') )
print ( format('Weight on Saturn: ','30s') + format(fSaturnWeightLB ,'.2f') )
print ( format('Weight on Uranus: ','30s') + format(fUranusWeightLB ,'.2f') )
print ( format('Weight on Neptune: ','30s') + format(fNeptuneWeightLB ,'.2f') )
print ( format('Weight on Pluto: ','30s') + format(fPlutoWeightLB ,'.2f') )
