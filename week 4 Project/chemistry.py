# I exceed the requirement by adding a while statement to keep asking the user chemical formular and to quit if the user press "q"

"""
This Program calculates the molar mass and the number of moles in a sample mass of a chemical compound
"""
#importing parse_formula from formula.py to converts a chemical formula for a molecule, 
# such as "C13H16N2O2" (melatonin), into a compound list, such as [["C", 13], ["H", 16], ["N", 2], ["O", 2]]. 
from formula import parse_formula

SYMBOL_INDEX = 0
ATOM_INDEX = 1

def main():
    while True:
        print("Please press the letter 'q' to quit\n")

        formula = input("Enter the chemical formula in capital letters (or press 'q' to quit)? ")
        if formula.lower() == "q":
            break

        size = float(input("Enter the sample in grams? "))

        periodic_table_dict= make_periodic_table() #calling the make_periodic_table function and storing the return value to a variable
        symbol_quantity_list = parse_formula(formula, periodic_table_dict) #I call the parse_formula function, pass in two parameters, 1st is the formula which is the user input
                                                                            #and the second is the returned value of make_periodic_table(),and storing the return value to a variable. 
                                                                            # This function is explained at the top of this program
        molar = compute_molar_mass(symbol_quantity_list, periodic_table_dict) #calling the compute_molar_mass function, pass in two parameters, 1st is the returned value of parse_formula,
                                                                                #the second is the returned value of make_periodic_table, and storing the return value to a variable

        moles = size/molar #calculating the number of moles

        print(f"\nThe molar mass is: {molar:.5f} grams/mole \n")
        print(f"The number of moles in the sample is {moles:.5f} moles\n")

    #This print statement comes up if the condition is false
    print("\nThank You for using the Moles and Molar Mass Calculator")

def make_periodic_table():
    periodic_table_dic= {
  # symbol: [name, atomic_mass]
  "Ac": ["Actinium", 227],
  "Ag": ["Silver", 107.8682],
  "Al": ["Aluminum", 26.9815386],
  "Ar": ["Argon", 39.948],
  "As": ["Arsenic", 74.9216],
  "At": ["Astatine", 210],
  "Au": ["Gold", 196.966569],
  "B": ["Boron", 10.811],
  "Ba": ["Barium", 137.327],
  "Be": ["Beryllium", 9.012182],
  "Bi": ["Bismuth", 208.9804],
  "Br": ["Bromine", 79.904],
  "C": ["Carbon", 12.0107],
  "Ca": ["Calcium", 40.078],
  "Cd": ["Cadmium", 112.411],
  "Ce": ["Cerium", 140.116],
  "Cl": ["Chlorine", 35.453],
  "Co": ["Cobalt", 58.933195],
  "Cr": ["Chromium", 51.9961],
  "Cs": ["Cesium", 132.9054519],
  "Cu": ["Copper", 63.546],
  "Dy": ["Dysprosium", 162.5],
  "Er": ["Erbium", 167.259],
  "Eu": ["Europium", 151.964],
  "F": ["Fluorine", 18.9984032],
  "Fe": ["Iron", 55.845],
  "Fr": ["Francium", 223],
  "Ga": ["Gallium", 69.723],
  "Gd": ["Gadolinium", 157.25],
  "Ge": ["Germanium", 72.64],
  "H": ["Hydrogen", 1.00794],
  "He": ["Helium", 4.002602],
  "Hf": ["Hafnium", 178.49],
  "Hg": ["Mercury", 200.59],
  "Ho": ["Holmium", 164.93032],
  "I": ["Iodine", 126.90447],
  "In": ["Indium", 114.818],
  "Ir": ["Iridium", 192.217],
  "K": ["Potassium", 39.0983],
  "Kr": ["Krypton", 83.798],
  "La": ["Lanthanum", 138.90547],
  "Li": ["Lithium", 6.941],
  "Lu": ["Lutetium", 174.9668],
  "Mg": ["Magnesium", 24.305],
  "Mn": ["Manganese", 54.938045],
  "Mo": ["Molybdenum", 95.96],
  "N": ["Nitrogen", 14.0067],
  "Na": ["Sodium", 22.98976928],
  "Nb": ["Niobium", 92.90638],
  "Nd": ["Neodymium", 144.242],
  "Ne": ["Neon", 20.1797],
  "Ni": ["Nickel", 58.6934],
  "Np": ["Neptunium", 237],
  "O": ["Oxygen", 15.9994],
  "Os": ["Osmium", 190.23],
  "P": ["Phosphorus", 30.973762],
  "Pa": ["Protactinium", 231.03588],
  "Pb": ["Lead", 207.2],
  "Pd": ["Palladium", 106.42],
  "Pm": ["Promethium", 145],
  "Po": ["Polonium", 209],
  "Pr": ["Praseodymium", 140.90765],
  "Pt": ["Platinum", 195.084],
  "Pu": ["Plutonium", 244],
  "Ra": ["Radium", 226],
  "Rb": ["Rubidium", 85.4678],
  "Re": ["Rhenium", 186.207],
  "Rh": ["Rhodium", 102.9055],
  "Rn": ["Radon", 222],
  "Ru": ["Ruthenium", 101.07],
  "S": ["Sulfur", 32.065],
  "Sb": ["Antimony", 121.76],
  "Sc": ["Scandium", 44.955912],
  "Se": ["Selenium", 78.96],
  "Si": ["Silicon", 28.0855],
  "Sm": ["Samarium", 150.36],
  "Sn": ["Tin", 118.71],
  "Sr": ["Strontium", 87.62],
  "Ta": ["Tantalum", 180.94788],
  "Tb": ["Terbium", 158.92535],
  "Tc": ["Technetium", 98],
  "Te": ["Tellurium", 127.6],
  "Th": ["Thorium", 232.03806],
  "Ti": ["Titanium", 47.867],
  "Tl": ["Thallium", 204.3833],
  "Tm": ["Thulium", 168.93421],
  "U": ["Uranium", 238.02891],
  "V": ["Vanadium", 50.9415],
  "W": ["Tungsten", 183.84],
  "Xe": ["Xenon", 131.293],
  "Y": ["Yttrium", 88.90585],
  "Yb": ["Ytterbium", 173.054],
  "Zn": ["Zinc", 65.38],
  "Zr": ["Zirconium", 91.224]
}
    return periodic_table_dic


def compute_molar_mass(symbol_quantity_list, periodic_table_dict):
    molar_mass = 0
    for lines in symbol_quantity_list: #iterating through compound list that i got from parse_formula. i.e CO2 has become [("C", 1) ("O", 2)]. 
                                        #("C", 1) ("O", 2) the values wrapped inside the parenthesis are called tuple. read more about it online
        
        symbol = lines[SYMBOL_INDEX] #getting the first value in the compound list which is the element symbol, i.e getting the first value of ("C", 1) ("O", 2) which is "C", "O"
        atoms = lines[ATOM_INDEX] #getting the second value in the compound list which is the atoms, i.e getting the second value of ("C", 1) ("O", 2) which is 1, 2

        if symbol in periodic_table_dict:   #Checking if the symbol (first value in compound list) is a key in the dictionary called "periodic_table_dict"
            key = periodic_table_dict[symbol] #accessing the values in the dictionary called "periodic_table_dict" with his key
            value = key[1]  #getting the second value in the dictionary which is the atomic mass

            total_value = value * atoms #multiplying the atomic mass with the element atoms

            molar_mass += total_value   #adding the result of the multiplications of atomic mass and the element atoms
        
    return molar_mass  #returning the molar mass to variable called molar in the main()

    

        
    

# This is called a Standard boilerplate to run the program
if __name__ == "__main__":
    main()