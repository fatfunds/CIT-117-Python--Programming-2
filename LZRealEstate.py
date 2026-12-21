#Author: Lukas Zarvis
#Assignment: Real Estate and Files
#Share what you liked about this assignment:
#I liked seeing how one list of sales could give me totals by city, ZIP code, and property type

# Share what you struggled with:
#I struggled with getting the file to load at first. I had a typo in the filename, and I needed to skip the header before converting prices to numbers.

# Which approach did you use to import the data and why did you choose it:
#I used csv.reader() because it was the approach given in examples. It splits each CSV row into a list, so i could get the fields I needed by their positions.

# How many dictionaries did you use for this assignment?
#I used three dictionaries: one for city totals, one for ZIP code totals, and one for property type totals.

# Share exactly 2 things you learned on this assignment:
# 1: After sorting the prices, I can find the median by taking the middle price for an odd count or averaging the two middle prices for an even count.
# 2: I can use a dictionary to keep a running total for each group by adding each sale price to the total for its key.

import csv


def getDataInput():
    recordsLZ = []

    with open("RealEstateData.csv", "r", newline="") as fileLZ:
        readerLZ = csv.reader(fileLZ)
        next(readerLZ, None) #Skip the first row since it just had the column names.

        for recordLZ in readerLZ:
            recordsLZ.append(recordLZ)

    return recordsLZ

def getMedian(pricesLZ):
    sortedPricesLZ = sorted(pricesLZ)
    iCountLZ = len(sortedPricesLZ)
    iMiddleLZ = iCountLZ // 2

    if iCountLZ % 2 == 1:
        return float(sortedPricesLZ[iMiddleLZ])
    #If there are two prices in the middle, take their average.
    return (sortedPricesLZ[iMiddleLZ - 1] + sortedPricesLZ[iMiddleLZ]) / 2

def printSummary(sHeadingLZ, totalsLZ):
    print(f"\nSummary by {sHeadingLZ}:")
    for sLabelLZ, fTotalLZ in totalsLZ.items():
        print(f"{sLabelLZ:<20} ${fTotalLZ:>15,.2f}")


def main():
    recordsLZ = getDataInput()
    pricesLZ = []
    cityTotalsLZ = {}
    zipTotalsLZ = {}
    typeTotalsLZ = {}

    for recordLZ in recordsLZ:
        sCityLZ = recordLZ[1].strip().title()
        sZipLZ = recordLZ[2].strip()
        sTypeLZ = recordLZ[7].strip()
        fPriceLZ = float(recordLZ[8].strip())

        pricesLZ.append(fPriceLZ)

        #Add this sale to the city, ZIP code, and property type totals.
        cityTotalsLZ[sCityLZ] = cityTotalsLZ.get(sCityLZ, 0.0) + fPriceLZ
        zipTotalsLZ[sZipLZ] = zipTotalsLZ.get(sZipLZ, 0.0) + fPriceLZ
        typeTotalsLZ[sTypeLZ] = typeTotalsLZ.get(sTypeLZ, 0.0) + fPriceLZ
    if not pricesLZ:
        print("No sales records found.")
        return

    fTotalLZ = sum(pricesLZ)
    fAverageLZ = fTotalLZ / len(pricesLZ)
    fMedianLZ = getMedian(pricesLZ)

    print(f"{'Minimum':<10} ${min(pricesLZ):>15,.2f}")
    print(f"{'Maximum':<10} ${max(pricesLZ):>15,.2f}")
    print(f"{'Sum':<10} ${fTotalLZ:>15,.2f}")
    print(f"{'Avg':<10} ${fAverageLZ:>15,.2f}")
    print(f"{'Median':<10} ${fMedianLZ:>15,.2f}")

    printSummary("Property Type", typeTotalsLZ)
    printSummary("City", cityTotalsLZ)
    printSummary("ZIP Code", zipTotalsLZ)

if __name__ == "__main__":
    main()
