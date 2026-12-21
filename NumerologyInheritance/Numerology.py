#Author: Lukas Zarvis
#Assignment: Numerology Classes Inheritance
from StringManipulationUsingStringFunctionsSlicingSplit import iNumber


class Numerology:
    def __init__(self, sName, sDOB):
        self.__sName = sName.upper()
        self.__sDOB = sDOB

        #Split the date once and reuse its parts.
        sMonth, sDay, sYear = sDOB.replace("/", "-").split("-")
        iMonth = int(sMonth)
        iDay = int(sDay)

        iLifePathTotal = 0
        for sDigit in sMonth + sDay + sYear:
            iLifePathTotal += int(sDigit)

        self.__iLifePathNumber = self.__reduceNumber(iLifePathTotal)
        self.__iBirthDayNumber = self.__reduceNumber(iDay)
        self.__iAttitudeNumber = self.__reduceNumber(iMonth + iDay)

        #Total the vowels and consonants in one pass through the name.
        iVowelTotal = 0
        iConsonantTotal = 0

        for sLetter in self.__sName:
            if "A" <= sLetter <= "Z":
                iValue = (ord(sLetter) - ord("A")) % 9 + 1

                if sLetter in "AEIOU":
                    iVowelTotal += iValue
                else:
                    iConsonantTotal += iValue


        self.__iSoulNumber = self.__reduceNumber(iVowelTotal)
        self.__iPersonalityNumber = self.__reduceNumber(iConsonantTotal)
        self.__iPowerNameNumber = self.__reduceNumber(self.__iSoulNumber + self.__iPersonalityNumber)

    def __reduceNumber(self, iNumber):
        #Fold the last digit into the rest of the number until one digit remains.
        while iNumber >= 10:
            iNumber = (iNumber % 10) + (iNumber // 10)

        return iNumber

    def getName(self):
        return self.__sName

    def getBirthdate(self):
        return self.__sDOB

    def getAttitude(self):
        return self.__iAttitudeNumber

    def getBirthDay(self):
        return self.__iBirthDayNumber

    def getLifePath(self):
        return self.__iLifePathNumber

    def getSoul(self):
        return self.__iSoulNumber

    def getPersonality(self):
        return self.__iPersonalityNumber

    def getPowerName(self):
        return self.__iPowerNameNumber

