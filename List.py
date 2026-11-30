#Where user can add filament names in the list
list_1 = []
list_1.append(input("Enter filament name: "))

#Request for the amount of filament and second list
list_2 = []
list_2.append(input("Enter filament amount (Grams): "))

#For when the user wants to see all the filament stored in the list
if input("Do you want to see filaments added? (y/n): ") == "y":
    print(list_1)
else:
    print("No filament requested.")
