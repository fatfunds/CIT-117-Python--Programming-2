#Author: Lukas Zarvis
#Assignment: Planetary Weights Dictionaries
#Date: 11/1/26

# What did you like about this assignment?:
#I liked revisiting this assignment and seeing how dictionaries and saved history could make it more useful. Instead of writing a separate calculation for each planet, I could loop through the gravity factors
#and use the same calculation for all of them.

#What did you struggle with:
#I had issues understanding how the saved history worked, especially when to load the dictionary and when to save it back to the file. Breaking the program into smaller steps
#helped me follow how previous entries and new results were stored together.

#How did you like working with dictionaries and pickling concepts?:
#I liked how dictionaries kept related information together, such as each planet's name and its gravity factor. Pickling took more time to understand,
# but I liked seeing the program remember results after closing it and running it again

#Share exactly 2 things you learned:
#I learned how nested dictionaries can organize multiple people's results, with each name connected to a dictionary of planetary weights.
#I learned how pickle.dump() to save a dictionary to a file and pickle.load() to bring it back when the program runs again.

import pickle

def main():
    dictGravityFactorsLZ= {
        "Mercury": 0.38,
        "Venus": 0.91,
        "our Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066
    }


    try:
        with open("lzPlanetaryWeights.db","rb") as fileLZ:
            dictPlanetHistory = pickle.load(fileLZ)
    except FileNotFoundError:
        dictPlanetHistory = {}

    sHistoryChoiceLZ = input("Would you like to see the history y/n: ").strip().lower()

    if sHistoryChoiceLZ == "y":
        for sNameLZ, dictPersonWeightsLZ in dictPlanetHistory.items():
            print(f"{sNameLZ}, here are your weights "
                  f"on our Solar System's planets.")

            for sPlanetLZ, fPlanetWeightLZ in dictPersonWeightsLZ.items():
                print(f"{'Weight on ' + sPlanetLZ + ':':<23}"
                      f"{fPlanetWeightLZ:10.2f}")

    while True:
        sNameLZ = input("What is your name (enter key to quit): ").strip()

        if sNameLZ == "":
            break

        if any(
            sNameLZ.casefold() == sExistingNameLZ.casefold()
            for sExistingNameLZ in dictPlanetHistory
        ):
            print("That name already exists. Enter a unique name.")
            continue

        while True:
            try:
                fEarthWeightLZ = float(input("What is your weight: "))
                break
            except ValueError:
                print("Invalid weight. Please enter a number.")

        dictPersonWeightsLZ = {}

        print(
            f"{sNameLZ}, here are your weights "
            f"on our Solar System's planets."
        )

        for sPlanetLZ, fGravityFactorLZ in dictGravityFactorsLZ.items():
            fPlanetWeightLZ = fEarthWeightLZ * fGravityFactorLZ

            dictPersonWeightsLZ[sPlanetLZ] = fPlanetWeightLZ

            print(
                f"{'Weight on ' + sPlanetLZ + ':':<23}"
                f"{fPlanetWeightLZ:10.2f}"
            )

        dictPlanetHistory[sNameLZ] = dictPersonWeightsLZ

    with open("lzPlanetaryWeights.db", "wb") as fileLZ:
        pickle.dump(dictPlanetHistory, fileLZ)

main()
