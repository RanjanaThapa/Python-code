import pymsgbox

def main():
# Input:Vehicle information,Mileage, Expenses, and Menu choices
# Process:Calculation for maintenance is required or not,Mileage since rotation
# Output:Vehicle information, Maintenance status and Expenses

    pymsgbox.alert("Welcome to Auto care- Car Maintenance and expenses Tracker",
                   "Smart Car Maintenance Tracker"
     )#dialog box is prepared to welcome user using pymsgbox which contain text and title of the project.


    # Vehicle information such as car name,model,manufacture year and current mileage
    name = input("Enter name of the car: ")
    model = input("Enter car model number: ")
    year = int(input("Enter car manufacture year: "))
    current_mileage = int(input("Enter current mileage: "))


if __name__ == "__main__":
    main()