# Name: Lucian Bragagiu
# Assignment: Real Estate List
# Reflection: I liked the organization and putting the things I learned into here.
# Where I struggled: Loops and getting used to using Functions.
# What is a list and how does it work? 
# Lists are an object that contains a multitude of data items, and capable of holding different item types.
# An example of how a list could be used in one of your projects:
# Multiple outputs of calculations can be listed, such as in the case of paint prices, purchases, and so on.

# getFloatInput string
def getFloatInput(strPromptLB):

    while True:
        try:
            fltValueLB = float(input(strPromptLB))

            if fltValueLB > 0:
                return fltValueLB
            else:
                print("Input a number that is greater than 0.")
        except ValueError:
            print("Input a number that is greater than 0.")

# getMedian string
def getMedian(lstValueLB):

    intCountLB = len(lstValueLB)

    if intCountLB % 2 == 1:
        intMiddleLB = intCountLB // 2
        fltMedianLB = lstValueLB[intMiddleLB]

    else:
        intMiddleLB = intCountLB // 2
        fltMedianLB = (
            lstValueLB[intMiddleLB - 1] +
            lstValueLB[intMiddleLB] ) / 2

    return fltMedianLB

# main calculation stuff
def main():
    lstSalesPricesLB = []

    while True:
        fltSalesPriceLB = getFloatInput(
            "Enter property sales value: ")
        lstSalesPricesLB.append(fltSalesPriceLB)
        strContinueLB = input(
            "More? Y / N: ")
        while strContinueLB not in ["Y", "N"]:
            strContinueLB = input(
                "More? Y / N: ")
        if strContinueLB == "N":
            break

    lstSalesPricesLB.sort()

    print(f"\nWith {len(lstSalesPricesLB)} entries:")
    for intIndexLB in range(len(lstSalesPricesLB)):

        print(f"Property {intIndexLB + 1}  $ "
            f"{lstSalesPricesLB[intIndexLB]:,.2f}")

    fltMinimumLB = min(lstSalesPricesLB)
    fltMaximumLB = max(lstSalesPricesLB)
    fltTotalLB = sum(lstSalesPricesLB)
    fltAverageLB = fltTotalLB / len(lstSalesPricesLB)
    fltMedianLB = getMedian(lstSalesPricesLB)
    fltCommissionLB = fltTotalLB * 0.03

    print(f"Minimum: $ {fltMinimumLB:,.2f}")
    print(f"Maximum: $ {fltMaximumLB:,.2f}")
    print(f"Total:   $ {fltTotalLB:,.2f}")
    print(f"Average: $ {fltAverageLB:,.2f}")
    print(f"Median:  $ {fltMedianLB:,.2f}")
    print(f"Commission: $ {fltCommissionLB:,.2f}")


main()