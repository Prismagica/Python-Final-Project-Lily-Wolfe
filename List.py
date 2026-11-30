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
        if filament in list_1:
            for x, y in zip(list_1, list_2):
                change = int(input("How much filament have you spent or bought (grams)?: "))
                if x == filament:
                    print(f" You now have {y - change} grams of filament!")

#For displaying list data
def display_list():
    l = zip(x, y)

repeat = "y"

while repeat == "y":
    
    if input("Would you like to save your filament? (y/n) ") == "y":
        add_name()
        filament_amount()
        
        if input("Have you had any changes in you filament amount? (y/n) ") == "y":
            adjust_amount()

        else:
            print("No changes made. ")

    else:
        print("No filament added ")
