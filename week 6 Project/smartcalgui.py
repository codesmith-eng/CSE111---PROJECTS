import tkinter as tk
from tkinter import Frame, Button





def main():
    root=tk.Tk()
    root.option_add("*Font","Arial 16") #setting the font and font size
    the_main = Frame(root) 
    the_main.master.title("SmartCal") #The title of the program
    the_main.pack(padx=3, pady=3, fill=tk.BOTH, expand=True) #setting the space elements in the program
    set_calculator(the_main)
    the_main.mainloop() #This code keeps the gui running till you close it

#This function is used to run the test this program
def evaluate_expression(expression):
     #This function evaluate a math expression and return the result as a string.
    #Returns 'Error' if the expression is invalid.
    try:
        result = eval(expression) #This code evaluates the math expression
        if isinstance(result, float) and result.is_integer(): #This code checks if the result is a float and if it is an integer (like 5.0)
            result = int(result) #If the result is a float that is an integer, it converts it to an integer (like 5)
        return str(result) #This code returns the result as a string
    except (SyntaxError, ZeroDivisionError, NameError,ValueError): #Catching errors
        return "Error"


def set_calculator(cal):
    empty_space = tk.Text(cal, width=25, height=2) #This is the entry box
    empty_space.grid(row=0, column=0, columnspan=5)

    #This indented function runs when all the buttons is been pressed and adds the pressed button value to the text box
    def insert_value(value):
        content = empty_space.get("1.0", tk.END).strip() #getting the whole input in the text widget

        operators = "+-*/" #This code put all the operators in a variable
        if value in operators and content and content[-1] in operators: #all the operators are been prevented from been entered twice
            return
        

        #if the user is typing a number
        if value.isdigit():

            if content.endswith("0"): #check if the last digit is in the box is 0
                
                #check if that 0 is not after a dot (like 0.5) and its the only number there
                #make sure it's not part of a bigger number like 10
                if len(content) == 1 or content[-2] in "+-*/": #check if its comes after an operator
                    empty_space.delete("end-2c") #delete that zero
        empty_space.insert(tk.END, value) #Insert the new value

    
    #This indented function runs when the backspace button is clicked
    def backspace():
        content = empty_space.get("1.0", tk.END).strip() #Get everything inside the Text widget, Start from line 1, character 0 ("1.0")
                                                        #Go all the way to the end (tk.END), and removes extra spaces and the hidden newline at the end.
        
        if content: #If the box is empty:content becomes an empty string Python treats that as False, so no errors,
                    #If there is text, the condition is true, it moves to the next line                
            empty_space.delete("end-2c") #This means delete one character
    
    
    def validate_input(event):
        if event.char in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuv'!;:wxyz[]{}!@#$\\?^&()_<>,|%": #This checks if the character that was pressed is in the string of characters that are not allowed in the calculator
            return "break" #This prevents the character from being inserted into the Text widget, effectively blocking any input that is not a number or an operator.

    empty_space.bind("<Key>", validate_input) #Bind keyboard events to the validate_input function, so that every time a key is pressed, the function checks if it's a valid input before allowing it to be entered into the Text widget.


    def calculate():
        expression = empty_space.get("1.0", tk.END).strip() #get the current text in the text widget from first line to the end
        try:
            result = evaluate_expression(expression) #compute the math expression
            empty_space.delete("1.0", tk.END) #clear the Text widget
            empty_space.insert(tk.END, str(result)) #show the result
        except (SyntaxError, ZeroDivisionError, NameError, ValueError):
            empty_space.delete("1.0", tk.END) #incase of error, this code deletes everything and text widget
            empty_space.insert(tk.END, "Error") #this code shows error if invalid


    # this line of code "command=" tells the button what to do when clicked
    # lambda: lets me pass the value ("1", "2", "+") into the tk.Text entry box
    num1 = Button(cal, text=" 1 ", command=lambda: insert_value("1"))
    num1.grid(row=1, column=1, padx=5, pady=5)
    num2 = Button(cal, text=" 2 ", command=lambda: insert_value("2"))
    num2.grid(row=1, column=2, padx=5, pady=5)
    num3 = Button(cal, text=" 3 ", command=lambda: insert_value("3"))
    num3.grid(row=1, column=3, padx=5, pady=5)
    addi = Button(cal, text=" + ", command=lambda: insert_value("+"))
    addi.grid(row=1, column=4, padx=5, pady=5)
    

    num4 = Button(cal, text=" 4 ", command=lambda: insert_value("4"))
    num4.grid(row=2, column=1, padx=5, pady=5)
    num5 = Button(cal, text=" 5 ", command=lambda: insert_value("5"))
    num5.grid(row=2, column=2, padx=5, pady=5)
    num6 = Button(cal, text=" 6 ", command=lambda: insert_value("6"))
    num6.grid(row=2, column=3, padx=5, pady=5)
    divi = Button(cal, text=" /  ", command=lambda: insert_value("/"))
    divi.grid(row=2, column=4, padx=5, pady=5)
    

    num7 = Button(cal, text=" 7 ", command=lambda: insert_value("7"))
    num7.grid(row=3, column=1, padx=5, pady=5)
    num8 = Button(cal, text=" 8 ", command=lambda: insert_value("8"))
    num8.grid(row=3, column=2, padx=5, pady=5)
    num9 = Button(cal, text=" 9 ", command=lambda: insert_value("9"))
    num9.grid(row=3, column=3, padx=5, pady=5)
    perce = Button(cal, text=" . ", command=lambda: insert_value("."))
    perce.grid(row=3, column=4, padx=5, pady=5)

    subtra = Button(cal, text="  -  ", command=lambda: insert_value("-"))
    subtra.grid(row=4, column=1, padx=5, pady=5)
    zero = Button(cal, text=" 0 ", command=lambda: insert_value("0"))
    zero.grid(row=4, column=2, padx=5, pady=5)
    multi =Button(cal, text=" × ", command=lambda: insert_value("*"))
    multi.grid(row=4, column=3,padx=5, pady=5)

    #this button is connected to the calculate function()
    #Anytime the equals button is pressed, it calls the calculate function to calculate
    total =Button(cal, text=" = ", command=calculate) 
    total.grid(row=4, column=4,padx=5, pady=5)

    #This button clears the entry box. This button is connected to the insert_value()
    clear = Button(cal, text=" C ", command=lambda: empty_space.delete("1.0", tk.END))
    clear.grid(row=5, column=2, padx=5, pady=5)

    #This button works as backspace for the calculator, this button is connected to the backspace()
    backsp = Button(cal, text="⌫", command=backspace)
    backsp.grid(row=5, column=3, padx=5, pady=5)




if __name__ == "__main__":
    main()