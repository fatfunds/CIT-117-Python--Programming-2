#Author: Lukas Zarvis
#Assignment: SQL and Python
#Code Name: CreateDatabase.py
#Reflection:
#I liked being able to take information from text files and store it in a database instead of having
#to work directly with the files.

#I struggled at first with understanding the difference between the database connection and the
# cursor. I also had to figure out how to prevent duplicate records when running the program multiple times

#DDL statements are used to define the structure of a database.
#I used CREATE TABLE to create the three tables and their columns.
#DML Statements are used to work with the data inside the tables.
#I used INSERT OR IGNORE to add records without creating duplicates.

#In my reporting program, SQL joins connect records from different tables
#using shared columns such as EmployeeID and Year. This lets me retrieve
#the employee's name, earnings, and yearly minimum in a single query

#Two things I learned:
#1. Primary keys can be used to prevent duplicate records.
#2. Parameterized SQL statements allow me to pass Python variables into SQL statements
#without building the values into the string

import sqlite3

#Establish a connection to the database
dbConnection = sqlite3.connect("lzSocialSecurity.db")
dbCursor = dbConnection.cursor()

# Create the employee table
dbConnection.execute("CREATE TABLE IF NOT EXISTS Employee (EmployeeID integer PRIMARY KEY, Name text)")

# Create the pay table
dbConnection.execute("CREATE TABLE IF NOT EXISTS Pay (EmployeeID integer, Year integer, Earnings real, PRIMARY KEY (EmployeeID, Year))")

# Create the SocialSecurityMinTable
dbConnection.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin (Year integer PRIMARY KEY, Minimum real)")

# Import employee records from the text file
with open("Employee.txt", "r") as fileEmployee:
    next(fileEmployee)

    for sLine in fileEmployee:
        sEmployeeID, sName = sLine.strip().split(",")
        iEmployeeID = int(sEmployeeID)

        sSQLStatement = "INSERT OR IGNORE INTO Employee (EmployeeID, Name) VALUES (?, ?)"
        dbConnection.execute(sSQLStatement, (iEmployeeID, sName))

# Import employee pay records
with open("Pay.txt", "r") as filePay:
    next(filePay)

    for sLine in filePay:
        sEmployeeID, sYear, sEarnings = sLine.strip().split(",")

        iEmployeeID = int(sEmployeeID)
        iYear = int(sYear)
        fEarnings = float(sEarnings)

        sSQLStatement = "INSERT OR IGNORE INTO Pay (EmployeeID, Year, Earnings) VALUES (?, ?, ?)"
        dbConnection.execute(sSQLStatement, (iEmployeeID, iYear, fEarnings))

# Import Social Security minimums
with open("SocialSecurityMinimum.txt", "r") as fileMinimum:
    next(fileMinimum)

    for sLine in fileMinimum:
        sYear, sMinimum = sLine.strip().split(",")

        iYear = int(sYear)
        fMinimum = float(sMinimum)

        sSQLStatement = "INSERT OR IGNORE INTO SocialSecurityMin (Year, Minimum) VALUES (?, ?)"
        dbConnection.execute(sSQLStatement, (iYear, fMinimum))

# Commit all inserted records
dbConnection.commit()

# Verify the number of records in each table
dbCursor.execute("SELECT COUNT(*) FROM Employee")
print(f"Employee records: {dbCursor.fetchone()[0]}")

dbCursor.execute("SELECT COUNT(*) FROM Pay")
print(f"Pay records: {dbCursor.fetchone()[0]}")

dbCursor.execute("SELECT COUNT(*) FROM SocialSecurityMin")
print(f"Social Security minimum records: {dbCursor.fetchone()[0]}")

# Close the database connection
dbConnection.close()

print("Database successfully populated.")