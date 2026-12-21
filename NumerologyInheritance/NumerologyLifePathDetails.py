#Author: Lukas Zarvis
#Assignment: Numerology Classes
# Code Name: NumerologyLifePathDetails.py
#Reflection:
#I liked being able to build on my original Numerology class. Adding a description
#made the Life Path result more interesting than just a number.

#I struggled at first with figuring out how to get the Life Path number
#from the parent class so i could look up the right description.

#The @property decorator lets me write client.LifePath like im reading an attribute. Python still runs the
#method that gets the number for me. That makes the code that uses the class easier to read.

#1. super().__init__() calls the parent constructor when I create a child object.
#2. I can use a Life Path number as a dictionary key to get its description.

from Numerology import Numerology

class NumerologyLifePathDetails(Numerology):
    __dDescriptions = {
        1: "The Independent: Wants to work/think for themselves",
        2: "The Mediator: Avoids conflict and wants love and harmony",
        3: "The Performer: Likes music, art and to perform or get attention",
        4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
        5: "The Adventurer: Likes to travel and meet others, often a extrovert",
        6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
        7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
        8: "The Executive: Gravitates to money and power",
        9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
    }

    def __init__(self, sName, sDOB):
        super().__init__(sName, sDOB)

    @property
    def Name(self):
        return self.getName()

    @property
    def Birthdate(self):
        return self.getBirthdate()

    @property
    def Attitude(self):
        return self.getAttitude()

    @property
    def BirthDay(self):
        return self.getBirthDay()

    @property
    def LifePath(self):
        return self.getLifePath()

    @property
    def Personality(self):
        return self.getPersonality()

    @property
    def PowerName(self):
        return self.getPowerName()

    @property
    def Soul(self):
        return self.getSoul()

    @property
    def getLifePathDescription(self):
        return self.__dDescriptions[super().getLifePath()]

    #Give the decorated getter the property name
    LifePathDescription = getLifePathDescription