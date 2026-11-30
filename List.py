#Where user can add filament names in the list
list_1 = list([])
def add_name():
    list_1.append(input("Enter filament name: "))

#Request for the amount of filament and second list
list_2 = list([])
def filament_amount():
    list_2.append(int(input("Enter filament amount (Grams): ")))

#To calculate changed amount in grams
def adjust_amount():
    if input("Would you like to change your filament details? (y/n) ") == "y":
        filament = input("Which filament are you changing? ")
#To find if the name the user requests is in the list
        if filament in list_1:
#For loop to pair the two lists together. x = filament names y = amount of grams. Zip pairs the two lists
            for x, y in zip(list_1, list_2):
#Changing list_2 
                change = int(input("How much filament have you spent or bought (grams)?: "))
                if x == filament:
                    print(f" You now have {y - change} grams of filament!")

#For displaying list data
def display_list():
    l = zip(x, y)

repeat = "y"
#While loop to continue the program
while repeat == "y":
#Option for user to save a filament
    if input("Would you like to save your filament? (y/n) ") == "y":
        add_name()
        filament_amount()
#Option to subtract or add filament
        if input("Have you had any changes in you filament amount? (y/n) ") == "y":
            adjust_amount()
#If the user does not want to make changes
        else:
            print("No changes made. ")
#If the user does not want to add any filament
    else:
        print("No filament added ")
