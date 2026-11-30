#Where user can add filament names in the list
list_1 = list([])
list_1.append(input("Enter filament name: "))

#Request for the amount of filament and second list
list_2 = list([])
list_2.append(input("Enter filament amount (Grams): "))



#For when the user wants to see all the filament stored in the list
if input("Do you want to see filaments added? (y/n): ") == "y":
  for x in list_1:
     for x in list_2:
         print(list_1, list_2)
         if input("Would you like to add another filament? (y/n): ") == "n":
            print ()