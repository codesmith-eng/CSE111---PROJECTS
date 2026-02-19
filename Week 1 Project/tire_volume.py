
#I import the datetime and math modules to use their functions
from datetime import datetime
import math

current_date = datetime.now()  

p= math.pi

#This program calculates the volume of a tire
print("Hello, welcome to the tire volume calculator\n\nPlease enter the right figures!\n")

#calling the datetime function to get the current date


#tire variable is used to call the print function to write the tire details to volume.txt
tire =" "


print("These are the tyres we have\n")
print(" width = 175mm, Ratio = 70, Diameter = 14.")
print(" width = 175mm, Ratio = 70, Diameter = 14.")
print(" width = 235mm, Ratio = 60, Diameter = 17.")
print(" width = 235mm, Ratio = 60, Diameter = 17.")
print(" width = 265mm, Ratio = 35, Diameter = 19.\n")
print("Please enter the tire dimensions to get the volume and price if available.\n")



tire_width = int(input("Enter the tire width in mm (e.g., 205): "))
ratio = int(input("\nEnter the aspect ratio (e.g., 60): "))
diameter = int(input("\nEnter the wheel diameter (e.g., 15): "))

#I calculate the volume using the formula given in the assignment
volume = p *tire_width**2 *ratio *(tire_width *ratio + 2540 * diameter) / 10000000000

print()
#I exceed the assignment requirement by adding conditions to check for tire prices based on the dimensions entered by the user
if tire_width == 175 and ratio == 70 and diameter == 14:
    print(f"The price is ₦58,000")
elif tire_width == 175 and ratio == 70 and diameter == 14:
    print(f"The price is ₦53,000")
elif tire_width == 235 and ratio == 60 and diameter == 17:
    print(f"The price is ₦92,000")
elif tire_width == 235 and ratio == 60 and diameter == 17:
    print(f"The price is ₦90,000")
elif tire_width == 265 and ratio == 35 and diameter == 19:
    print(f"The price is ₦226,000")    
else:
    print("We do not have the price for the tire dimensions you entered.")


print(f'\nAs at {current_date:%Y-%m-%d},The approximate volume is {volume:.2f} liters\n')


buy = input("Do you want to buy the tyre with these dimensions (yes/no): ")
if buy.lower() == "yes":
    phone = input("please enter your phone number to contact you? ")
    print("Thank you for patronizing us, one of our agents will contact you shortly!")

    #if the user wants to buy the tire, I write the details to volume.txt
    #Writing and saving user inputs and calculation to a text file
    with open("volume.txt", mode="at") as files:
    # i can also use files.write below to write to the file but the mode will be "a"
    #I used the variable tire as an empty string to call the print function to write to volume.txt
        print(tire, end=" ", file=files)
        print(f'As at {current_date:%Y-%m-%d},  Tire details = Width: {tire_width}, Ratio: {ratio}, Diameter: {diameter}, Volume: {volume:.2f}, Client Number: {phone}', file=files)

#if the user does not want to buy the tire, no information is written to volume.txt    
elif buy.lower() == "no":
    print("Thank you. Have a great day!")
else:
    print("Invalid input. Please respond with 'yes' or 'no'.")





