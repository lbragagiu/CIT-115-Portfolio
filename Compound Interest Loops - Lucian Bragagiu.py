# Name: Lucian Bragagiu
# Assignment: Compound Interest
# Reflection: Similar to the Planetary Weights project, being able to figure out and try and think of a solution, coming up with different 
# ideas and experimenting.
# My struggle was figuring out how to translate the formula into Python, I also forgot about converting the interest rate, so my value ended 
# up exploding massively. Figured it out though!
# The paranthesis are used in the formula in order to tell the computer which part to calculate first, and to go in order.
# 1. Properly converting formulas into lines of code
# 2. Handling more complex formulas then in the Planetary Weights project
# 3. It's less that I learned it from this, but I think I got a good hang of floats, ints, strs, and formats now, feel a lot more comfortable 
# with it.


# Input - Asking for the numbers from the user
fPrincipalLB = float(input("Enter the starting principal: "))
fRateLB = float(input("Enter the annual interest rate: "))
iCompoundLB = int(input("How many times per year is the interest compounded? "))
iInterestLB = int(input("For how many years will the acconunt earn interest? "))

# Quickly turning the interest rate into a proper decimal
fRateLB = fRateLB / 100

# Calculation
fFV = fPrincipalLB * (1 + fRateLB / iCompoundLB) ** (iCompoundLB * iInterestLB)

# Output
print ('At the end of 2 years, you will have $' + format(fFV ,'.2f') )