# Name: Lucian Bragagiu
# Assignment: Code Temperature Converter 
# Reflection: Initially, I struggled with trying to figure out how to have the calculation check for 212/100, and also then proceed onwards. But I quickly found out about using a second if/else statement, and although the first time wasn't successfull, I figured it out eventually.
# The If statement essentially checks to see if the circumstances fit what its attached to. Else is in the instance it doesn't meet that exact circumstance. 
# Elif is "else if", which lets you check multiple circumstances.
# Three things I learned:
# 1. How to use if/else statements
# 2. How to check for a range of numbers for a input check
# 3. How to raise a system exit

# Printing the welcome message
print ("Welcome to Lucian's Temperature Converter!")

# User Input
fTempLB = float(input("Enter a temperature: "))

fScaleLB = input("Is the temperature F for Fahrenheit or C for Celsius? ")

# Fahrenheit

if fScaleLB == "F":
    if fTempLB > 212:
        print ("Temperature cannot be above 212.")
        raise SystemExit
    else:
        fConCelLB = (5.0 / 9) * (fTempLB - 32)
        print ("Temperature in Celsius: ", fConCelLB)

# Celsius

if fScaleLB == "C":
    if fTempLB > 100:
        print ("Temperature cannot be above 100.")
        raise SystemExit
    else:
        fConCelLB = (9 / 5.0) * (fTempLB - 32)
        print ("Temperature in Fahrenheit: ", fConCelLB)
