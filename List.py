
#Where user can add filament names in the list
list_1 = list([])
list_1.append(input("Enter filament name: "))

#Request for the amount of filament and second list
list_2 = list([])
list_2.append(int(input("Enter filament amount (Grams): ")))

#To calculate changed amount in grams
if input("Would you like to change your filament details? (y/n) ") == "y":
    filament = input("Which filament are you changing? ")
    if filament in list_1:
         for x, y in zip(list_1, list_2):
            change = int(input("How much filament have you spent or bought (grams)?: "))
            if x == filament:
                for f, n in zip(list_1, list_2):
                    print(y - change)