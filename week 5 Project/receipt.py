#I exceed the requirement by writing a coupon code at the bottom of the receipts
#I also write a code that will give a buy one, get one half off discount for item DO83

import random
from datetime import datetime
import csv #import the csv module to read the csv files

current_date = datetime.now() #calling the datetime function to get the current date
date_time = current_date.strftime("%a, %b-%d-%Y, %I:%M:%S %p") #formatting the date and time to be used in the receipt

def main():
    try:
        key_column_index = 0 
        price_index = 2
        print("------ShopRite-------\n")

        print("You have a 50% off for this product 'D083' if you buy 2 or more of it\n")

        #creating a list of coupons and using the random.choice to select a random coupon for the customer
        coupon = random.choice(["ARTTEF", "BEFTIE", "JEKEAG", "ARUKEG", "JUYWEI", "UTMIEH", "IUTFJK"]) 
        
        #products_list contains a returned dictionary from the read_dictionary( )
        products_list= read_dictionary("products.csv", key_column_index)
        
        d083_discount = half_off(products_list)
        
        
        print("---Receipts---")

        tax = .06
        total = 0
        tot = 0

        coupon_key = [] #An empty list to store the 1st index of the key of the dictionary 
                        #which will be used to select a random item for the coupon discount


        with open("request.csv", "rt") as request: #opening the request.csv file
            request = csv.reader(request) #using the csv reader to open the request.csv file
            next(request) #skipping the the heading of the request.csv
            for line in request: #looping through the request.csv file
                lines = line[0] #getting the value in the 1st index in request.csv file  
                quantity = int(line[1])

                tot += quantity #Adding up the second value in the request.csv file to get the total number of requested items

                if lines in products_list:  #checking if the value in first index is in the returned dictionary
                    key = products_list[lines] #using the values in the 1st index in the request.csv as 
                                                    #key to search for items in the dictionary
                        
                    key_one = key[1] #getting the 1st index of the key of the dictionary
                    
                    coupon_key.append(key_one) #adding the 1st index of the key of the dictionary to the coupon_key list
                    
                    price = key[price_index]#getting the 2nd of the key of the dictionary 
                
                    total += float(price) * quantity#Adding the subtotal

                    tax_amount = total * tax #Calculating the tax amount
                    
                    total_amount = total + tax_amount #Calculating the total amount 


                        
                print(f"{key_one}: {quantity} @ {price}")
            
            #Using the random.choice to select a random item from the coupon_key list to apply the discount on that item
            key_coupon = random.choice(coupon_key) 

            print(f"Number of Items Requested is: {tot}")
            print(f"Subtotal is: {total:.2f}")
            print(f"Sales Tax is: {tax_amount:.2f}")
            print(f"Total is: {total_amount:.2f}")
            print("\n---COUPON---")
            print(f"Save 10% on your next purchase of {key_coupon} with this code '{coupon}'")
            print("Thank you for shopping with us at ShopRite")
            print(date_time)

    #handling errors
    except FileNotFoundError as not_found_err:
        print("File does not exist")
    except PermissionError as perm_err:
        print("You do not have the permission to access this file")
    except KeyError as key_err:
       print(f"We do not have the item {key_err} in our store")


def half_off(products_list):
    discount_amount = 0.375 #The discount amount for D083
    question = int(input("Enter quantity of D083: "))
    price = products_list["D083"][2] #getting the price of D083 from the returned dictionary
    price_float = float(price) #converting the price of D083 to a float to be used in the calculation of the discount amount
    if question >= 2:
        discount = (price_float * question) - discount_amount #Calculating the discount amount for D083
        print(f"Your discount is {discount:.2f}\n")
    else:
        print("You do not qualify for the 50% off for this product 'D083'\n")


def read_dictionary(filename, key_column_index):

    p_dictionary = {} #The dictionary
    with open(filename, "rt") as file: #opening opening products.csv and naming it file
        file = csv.reader(file) #Using csv reader to open the csv file
        next(file) #skipping the header in the csv file
        for row in file: #looping through the csv file
            key = row[key_column_index] #getting the 1st index of the csv file
            p_dictionary[key] = row #Adding the csv to a dictionary making the first index a key
    return p_dictionary



if __name__ == "__main__":
    main()