#Author: Lukas Zarvis
#Assignment: Numerology Classes
#Reflection:
#I liked how this assignment allowed me to separate the calculations from the main program,
#making the code more organized and reusable.

#I struggled with figuring out an efficient way to convert letters into their corresponding numerical values
#without using a large number of if statements

#I could rewrite my previous Planetary Weights assignment using a class that stores the user's name and Earth weight, with methods
#that calculate their weight on different planets

#Two things I learned:
#1. Private helper methods can reduce repetitive code by allowing multiple methods within a class to reuse the same logic

#2. The __str__ method allows me to control how an object is displayed when passed to the print() function, keeping the output formatting within the class itself.



from datetime import datetime
from Numerology import Numerology

class UseNumerology:

    #Validate the format and values of the birth date
    @staticmethod
    def __validDate(dob):
        if len(dob) != 10:
            return False

        if dob[2] not in "-/" or dob[5] != dob[2]:
            return False

        digits = dob[0:2] + dob[3:5] + dob[6:10]

        for digit in digits:
            if digit not in "0123456789":
                return False



        try:
            datetime.strptime(dob.replace("/","-"),"%m-%d-%Y")
            return True
        except ValueError:
            return False

    @staticmethod
    def main():
        name = input("Enter your birth name: ").strip()

        while not name:
            name = input("Enter a valid birth name: ").strip()

        dob = input("Enter your birth date (mm-dd-yyyy): ").strip()

        while not UseNumerology.__validDate(dob):
            dob = input("Enter a valid birth date: ").strip()

        #Create the Numerology object
        client = Numerology(name, dob)

        #Display the results
        print()
        print(client)


if __name__ == "__main__":
    UseNumerology.main()