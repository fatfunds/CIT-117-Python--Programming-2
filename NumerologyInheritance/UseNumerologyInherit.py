#Author: Lukas Zarvis
#Assignment: Numerology Classes
#Code Name: UseNumerologyInherit.py
#Reflection:
#I liked seeing the whole program work from the input prompts to the
#finished reading. I also liked that it could ask for the date again
#if someone entered one that didn't exist.
#
#I had trouble matching each print statement to the right property.
#I used Birthdate on the Life Path line at first, so the date printed
#twice even though the program ran.
#
#The @property decorator lets me read a result in a print statement
#with something like client.LifePath. The method still runs when I
#read it, but the print statement stays easy to follow.
#
#Two things I learned:
# 1. A date can have the right format and still be invalid, like February 30.
# 2. A program can run without errors and still display the wrong value, so I need to check what each line actually prints.







from datetime import datetime
from NumerologyLifePathDetails import NumerologyLifePathDetails

class UseNumerologyInherit:

    #Validate the format and values of the birth date
    @staticmethod
    def __validDate(sDOB):
        if len(sDOB) != 10:
            return False

        if sDOB[2] not in "-/" or sDOB[5] != sDOB[2]:
            return False

        sDigits = sDOB[:2] + sDOB[3:5] + sDOB[6:]

        for sDigit in sDigits:
            if sDigit not in "0123456789":
                return False


        #Reject impossible calendar dates
        try:
            datetime.strptime(sDOB.replace("/","-"),"%m-%d-%Y")
            return True
        except ValueError:
            return False

    @staticmethod
    def main():
        name = input("Enter your birth name: ").strip()

        while not name:
            name = input("Enter a valid birth name: ").strip()

        dob = input("Enter your birth date (mm-dd-yyyy): ").strip()

        while not UseNumerologyInherit.__validDate(dob):
            dob = input("Enter a valid birth date: ").strip()

        #Create the Numerology object
        client = NumerologyLifePathDetails(name, dob)

        # Display the results using the properties.
        print()
        print(f"Client Name: {client.Name}")
        print(f"Client DOB: {client.Birthdate}")
        print(f"Life Path: {client.LifePath}")
        print(f"Attitude: {client.Attitude}")
        print(f"Birthday: {client.BirthDay}")
        print(f"Personality: {client.Personality}")
        print(f"Power Name: {client.PowerName}")
        print(f"Soul: {client.Soul}")
        print(f"Life Path Description: {client.LifePathDescription}")


if __name__ == "__main__":
    UseNumerologyInherit.main()