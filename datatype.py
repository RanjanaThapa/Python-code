import tkinter as tk
from tkinter import messagebox
from datetime import datetime,timedelta
#datetime is used to work with date and time and timedelta used to represent certain period of time.

import random

# requirement 2:IPO
# Input(I): Vehicle information, Mileage, Menu choices,Random number,last maintenance date,Exit confirmation
         #Oil maintenance expense,Tire maintenance expense,Brake maintenance expense,Battery maintenance expense
# Process(P): Calculation for maintenance status, Mileage since rotation,calculate the next service date,
         #Generate random maintenance tips, Calculate total expenses,Check user's Yes/No response
# Output(O): Vehicle information, Maintenance status,next maintenance service date,
          #Random maintenance tip, Total maintenance expenses and Exit message

# Requirement 1: program setup of main() module
def main():
    #Requirement 3: Welcome dialog box
    messagebox.showinfo("Auto Care",
                   "Welcome to Auto care- Car Maintenance and expenses Tracker"
    )# welcome message using messagebox.showinfo()

    #Required vehicle information such as car name,model,manufacture year and current mileage ask from user
    name = input("Enter name of the car: ")
    model = input("Enter car model: ")
    year = int(input("Enter car manufacture year: "))
    current_mileage = int(input("Enter current mileage of car: "))

    while True:

        #Requirement 4: Numbered Input Menu
        print("\n =========AUTO CARE MENU========= ")
        print("1.View Vehicle Information")
        print("2.Check Oil Change")
        print("3.Check Tire Rotation")
        print("4. Calculate Maintenance Expenses")
        print("5.Random Maintenance Tip")
        print("6.Next Maintenance Service Date")
        print("7.Exit")

        #Ask user for menu choice
        choice = input("Choose any option from menu: ")

        #Requirement 5: using if/elif/else statement to process the menu choice
        if choice == "1":

            print("\nVehicle Information")
            print("Name of car:", name)
            print("Model:", model)
            print("Manufacture year:", year)
            print("Current Mileage of car is:", current_mileage)

        elif choice == "2":

            last_oil_change=int(input("Enter mileage at last oil change:"))

            #Requirement 6: Mathematical Calculation
            #Calculate when the next oil change is due.
            mileage_since_oil = current_mileage - last_oil_change
            print("Mileage since last oil change is :", mileage_since_oil)

            # Check whether oil change is due or not.5,000 km is a simple assumed maintenance interval.
            if mileage_since_oil >= 5000:
                print("Oil change is due.")
            else:
                print("Oil change is not due yet.")

        elif choice == "3":

            last_rotation = int(input("Enter mileage at last tire rotation done: "))

            #Calculate when tire rotation is due
            mileage_since_rotation = current_mileage - last_rotation
            print("Mileage since last tire rotation:", mileage_since_rotation)

            # Check whether tire rotation is due or not.5,000 km is a simple assumed maintenance interval.
            if mileage_since_rotation >=5000:
                print("Tire rotation is due.")
            else:
                print("Tire rotation is not due yet.")

        elif choice == "4":
            print("\n====== Maintenance Expenses ======")

            # Ask the user for different maintenance cost
            oil_cost = float(input("Enter oil change expense: $"))
            tire_cost = float(input("Enter tire rotation expense: $"))
            brake_cost = float(input("Enter brake maintenance expense: $"))
            battery_cost = float(input("Enter battery maintenance expense: $"))

            # Calculate the  total maintenance expenses of car
            total_expenses = ( oil_cost + tire_cost+ brake_cost+ battery_cost)

            # Display total  expense required for maintenance
            print("Total Maintenance Expenses of car is :$", total_expenses)

        elif choice == "5":

            #Requirement7: Generate random number to select one maintenance tip
            tips=[
                "Check engine oil regularly",
                "Rotate tyres regularly",
                "Check tyre pressure every month",
                "Check your brake condition regularly",
                "Check your car battery"
            ]
            tip_num=random.randint(0,len(tips) - 1)

            #display the selected maintenance tip
            print("\nMaintenance Tip:")
            print(tips[tip_num])

        elif choice=="6":
        #Requirement 10 :Another feature that is research by myself is datetime.
        # This feature calculate the next maintenance service date.
            last_maintenance=input("Enter last maintenance date (YYYY-MM-DD): ")
        # Converting text into date
            last_maintenance_date = datetime.strptime(last_maintenance, "%Y-%m-%d")
        #180 days interval is used for simple calculation.
            next_maintenance = last_maintenance_date + timedelta(days=180)

            print("Last maintenance done date:", last_maintenance_date.strftime("%Y-%m-%d"))
            print("Next maintenance service date:", next_maintenance.strftime("%Y-%m-%d"))



        elif choice == "7":

            # Requirement #9: # Requirement #9: Use askyesno() dialog box to confirm whether the user wants to exit
            answer = messagebox.askyesno(
                "Exit",
                "Are you sure you want to exit?"
            )

            #Confirm whether the user wants to exit the application
            if answer:
                print("Thank you for using Auto Care!!")
                break

            else:
                print("Returning back to menu")

        else:

            print("Invalid choice. Please select option  from 1 to 7.")

#--------------------------------------------------------------------------
# Run main function
#Requirement 1: Invoke main()
if __name__ == "__main__":
    main()