#Author: Lukas Zarvis
#Assignment: Password Validator
#Date: 10/20/26
#Course: Python Programming 2 - CIT-117-D02 - 2026FA

#Reflection:
# What did you like about this assignment?
#I really enjoyed working on question #13 it was a fun issue to solve. I actually have done something similar
#for a personal C# project i was working on so this was cool timing to have my mind so fresh on it.

# What did you struggle with?
#I struggled with a few of the questions, especially when deciding which string methods to use for these questions.
#Most notably I used the method isnumeric() at first to determine if the string contained a digit between  0-9. However, I switched
#to using sCharacterLZ in '0123456789' because "Exponents, like ² and ¾ are also considered to be numeric values"

# How did you write your code to be efficient and reduce redundancy?
#One While Loop handles Retries, so you dont repeat the password prompt after every failed check.
#One Character loop checks uppercase, lowercase, numeric, and special characters together instead of using four separate loops.
#sCheckedLZ prevents counting and  reporting the same repeated character multiple times

# What are two things you learned?
#A variety of new string methods, using boolean flags to control a loop, finding repeated characters using .lower() and .count().
#I learned how to use split() and string indexing to extract the first letter of each name and combine them into initials
#I learned why counters must reset inside the validation loop so each password is checked without carrying over previous counts

def main():
    sNameLZ = input("Enter full name such as John Smith: ")
    sInitialsLZ = ""

    for sNamePartLZ in sNameLZ.split():
        sInitialsLZ += sNamePartLZ[0]

    bValidLZ = False

    iMinIndexLZ = 8
    iMaxIndexLZ = 12

    while not bValidLZ:
        sPasswordLZ = input("Enter new password: ")
        bValidLZ = True
        iUpperCountLZ = 0
        iLowerCountLZ = 0
        iNumericCountLZ=0
        iSpecialCountLZ=0

        if len(sPasswordLZ) < iMinIndexLZ or len(sPasswordLZ) > iMaxIndexLZ:
            print("Password must be between 8 and 12 characters.")
            bValidLZ = False
        if  sPasswordLZ.lower().startswith("pass"):
            print("Password cannot start with the phrase Pass")
            bValidLZ = False
        for sCharacterLZ in sPasswordLZ:
            if sCharacterLZ.isupper():
                iUpperCountLZ += 1
            if sCharacterLZ.islower():
                iLowerCountLZ += 1
            if sCharacterLZ in '0123456789':
                iNumericCountLZ += 1
            if sCharacterLZ in "!@#$%^":
                iSpecialCountLZ += 1



        if iUpperCountLZ ==0:
            print("Password must contain at least 1 uppercase letter.")
            bValidLZ = False
        if iLowerCountLZ ==0:
            print("Password must contain at least 1 lowercase letter.")
            bValidLZ = False
        if iNumericCountLZ ==0:
            print("Password must contain at least 1 number (0-9)")
            bValidLZ = False
        if iSpecialCountLZ ==0:
            print("Password must contain at least 1 of these special characters '!@#$%^'.")
            bValidLZ = False
        if sInitialsLZ.lower() in sPasswordLZ.lower():
            print("Password must not contain user initials.")
            bValidLZ = False

        sLowerPasswordLZ =  sPasswordLZ.lower()
        sCheckedLZ = ""
        bHeadingPrintedLZ = False

        for sCharacterLZ in sLowerPasswordLZ:
            if sCharacterLZ not in sCheckedLZ:
                iCountLZ = sLowerPasswordLZ.count(sCharacterLZ)

                if iCountLZ > 1:
                    if not bHeadingPrintedLZ:
                        print("These characters appear more than once:")
                        bHeadingPrintedLZ = True

                    print(sCharacterLZ,"appears",iCountLZ,"times.")
                    bValidLZ  = False

                sCheckedLZ  += sCharacterLZ




    print("Password is valid and OK to use.")


main()