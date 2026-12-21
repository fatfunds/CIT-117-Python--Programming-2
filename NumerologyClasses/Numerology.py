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

class Numerology:
    def __init__(self, sName, sDOB):
        self.__name = sName.upper()
        self.__dob = sDOB

    def getName(self):
        return self.__name

    def getBirthdate(self):
        return self.__dob

    #Reduce a number to a single digit
    def __reduceNumber(self, number):
        while number > 9:
            total = 0

            for digit in str(number):
                total += int(digit)

            number = total

        return number

    #Convert a letter to its numerical value
    def __letterValue(self, letter):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        if letter in alphabet:
            return alphabet.index(letter) % 9 + 1

        return 0


    #Calculate the Life Path Number
    def getLifePath(self):
        total = 0

        for digit in self.__dob:
            if digit.isdigit():
                total += int(digit)

        return self.__reduceNumber(total)

    #Calculate the Birthday Number
    def getBirthDay(self):
        day = int(self.__dob[3:5])

        return self.__reduceNumber(day)

    #Calculate the Attitude Number
    def getAttitude(self):
        month = int(self.__dob[0:2])
        day = int(self.__dob[3:5])

        return self.__reduceNumber(month + day)

    #Calculate the Soul Number
    def getSoul(self):
        total = 0

        for letter in self.__name:
            if letter in "AEIOU":
                total += self.__letterValue(letter)

        return self.__reduceNumber(total)

    #Calculate the Personality Number
    def getPersonality(self):
        total = 0

        for letter in self.__name:
            if "A" <= letter <= "Z" and letter not in "AEIOU":
                total += self.__letterValue(letter)

        return self.__reduceNumber(total)

    #Calculate the Power Name Number
    def getPowerName(self):
        return self.__reduceNumber(self.getSoul() + self.getPersonality())

    #Return a string representation of the Numerology object
    def __str__(self):
        return (
            f"Client Name: {self.getName()}\n"
            f"Client DOB: {self.getBirthdate()}\n"
            f"Life Path: {self.getLifePath()}\n"
            f"Attitude: {self.getAttitude()}\n"
            f"Birthday: {self.getBirthDay()}\n"
            f"Personality: {self.getPersonality()}\n"
            f"Power Name: {self.getPowerName()}\n"
            f"Soul: {self.getSoul()}"
        )