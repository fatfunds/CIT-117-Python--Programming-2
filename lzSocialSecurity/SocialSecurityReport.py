#Author: Lukas Zarvis
#Assignment: SQL and Python
#Code Name: SocialSecurityReport.py
#Reflection:
#I liked seeing how information from three separate tables could be combined
#into one report using SQL.

#I struggled a little with understanding how the tables were connected and how to retrieve
#the correct values from returned tuples.

#DDL statements create the structure of the database, while DML statements allow me to work
#with the data stored inside it. I used these statements in my database creation program.

#The SQL joins in this program connect Employee to Pay using the EmployeeID column.
#Pay is then connected to SocialSecurityMin using the Year column. This allows me to compare
#each employee's earnings to the minimum for that specific year.

#Two things I learned:
#1. SQL can join multiple tables together in a single SELECT statement.
#2. I can unpack the tuples returned by fetchall() into individual variables to make my code
#easier to read.
import sqlite3



# Establish a connection to the existing database
dbConnection = sqlite3.connect("lzSocialSecurity.db")
dbCursor = dbConnection.cursor()

# Join the employee, pay, and Social Security minimum tables
sSQLSelect = "SELECT Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMin.Minimum FROM Employee, Pay, SocialSecurityMin WHERE Employee.EmployeeID = Pay.EmployeeID AND Pay.Year = SocialSecurityMin.Year ORDER BY Employee.Name, Pay.Year"

dbCursor.execute(sSQLSelect)

print(f"{'Employee Name':<20} {'Year':<6} {'Earnings':>15} {'Minimum':>15} {'Include':<7}")

# Display the results of the SQL query
for tupSQLRows in dbCursor.fetchall():
    sName, iYear, fEarnings, fMinimum = tupSQLRows

    # Determine if earnings meet the yearly minimum
    if fEarnings >= fMinimum:
        sInclude = "Yes"
    else:
        sInclude = "No"

    print(f"{sName:<20} {iYear:<6} {fEarnings:>15,.2f} {fMinimum:>15,.2f} {sInclude:<7}")

dbConnection.close()