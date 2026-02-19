"""
This program calculates the strength of password
"""

# I exceed the requirements by adding filenotfound error to handle error cases if the computer could not find the wordlist.txt or password.txt

#this characters are within the global variable scope
# Character type provided for the assignment
LOWER = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
SPECIAL = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?", "/", "\\", "`", "~"]

#Anytime this word_in_file() is called, it will iterate through the file it was called for 
def word_in_file(word, filename, case_sensitive=False):
    #i check if a word exists in a given file
    try:
        # I use utf-8 encoding and .strip() as requested
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                clean_word = line.strip()
                if case_sensitive:
                    if word == clean_word:
                        return True
                else:
                    if word.lower() == clean_word.lower():
                        return True
        return False
    except FileNotFoundError:   
        print(f"This is an error: The file {filename} was not found.")
        return False

#This function is an iteration to through the user input and the LOWER, UPPER, DIGITS, & SPECIAL character at the top
#it will check if the characters are in the user_input and return True if it is there, if not it will return False
def word_has_character(word, character_list):
    # This function returns True if any character in character_list is found in word."""
    for char in word:
        if char in character_list:
            return True
    return False

def word_complexity(word):
    # I Calculates complexity score (0-4) based on the character the user types in
    score = 0
    #I called the word_has_character function and passed two parameters to check if characters in the user_input are also
    
    if word_has_character(word, LOWER):
        score += 1
    if word_has_character(word, UPPER):
        score += 1
    if word_has_character(word, DIGITS):
        score += 1
    if word_has_character(word, SPECIAL):
        score += 1
    return score

#the two of password_strength parameters was given a default, they are min_length=10, strong_length=16, 
# when it was called in the main(), there is no need of passing the parameters again
def password_strength(password, min_length=10, strong_length=16):
    """Determines password strength from 0 to 5 based on security rules."""
    # The file paths for the two documents
    dict_file = r"C:\Users\MOZAIC\OneDrive\CSE 111 ASSIGNMENTS\wordlist.txt"
    top_file = r"c:\Users\MOZAIC\OneDrive\CSE 111 ASSIGNMENTS\toppasswords.txt"

    #I called word_in_file() to check through both dictionary and password
    # I check through the dictionary = (case-insensitive)
    #I passed in the dictionary path as 2nd parameter to the word_file function so that iterate through it in its body of function in line 8
    if word_in_file(password, dict_file, case_sensitive=False):
        print("Password is a dictionary word and is not secure.")
        return 0
    
    #I check through the password list = (Case-Sensitive)
    #I passed in the password path as 2nd parameter to the word_file function so that iterate through it in its body of function in line 8
    if word_in_file(password, top_file, case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        return 0
    
    #i checked the minimum length 
    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1
    
    #i checked the maximum length
    if len(password) >= strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5
    
    #I called the word_complexity function, pass its parameter and assign it to a variable 
    complexity = word_complexity(password)
    strength = 1 + complexity
    return strength

def main():
    # The while loop to keep asking for user input
    while True:
        user_input = input("Please enter a password to test (or press 'q' to quit): ")
        
        # this line of code will quit the program if user enters 'q' or 'Q'
        if user_input.lower() == "q":
            break

        #calling the password_strength() to get the user_input as parameter
        # There is no need to pass in the remaining two parameters min_length=10, strong_length=16 in the header 
        # because they have been assigned a default value    
        result = password_strength(user_input)
        print(f"The password strength score is: {result}\n")

# This is called a Standard boilerplate to run the program
if __name__ == "__main__":
    main()