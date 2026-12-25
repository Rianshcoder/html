import sys
def initialphonebook():
    rows, col =int(input("Please enter initial number of contacts.")),5
    phonebook = []
    print(phonebook)
    for i in range(rows):
        print("\nEnter contact %d details in the following orders(ONLY):"% (i+1))
        print("NOTE: * indicates mandatory fields")
        print(".............................................................................")
        temp = []
        for j in range(col):
            if j == 0:
                temp.append(str(input("Enter Name* = ")))
                if temp [j] == '' or temp [j] == '':
                 sys.exit("Name is a mandatory field.Process exiting due to blank field...")
            if j == 1:
               temp.append(int(input("Enter Number* = ")))
            if j == 2:
               temp.append(int(input("Enter an email address* = ")))
               if temp [j] == '' or temp [j] == '':
                  temp[j] = None
            if j == 3:
               temp.append(int(input("Enter date of Birth(dd/mm/yy)* = ")))
               if temp [j] == '' or temp [j] == '':
                  temp[j] = None
            if j == 4:
               temp.append(int(input("Enter Category(Family/Friends/Work/Other)* = ")))
               if temp [j] == '' or temp [j] == '':
                  temp[j] = None
        phonebook.append(temp)
    print(phonebook)
    return phonebook

def menu():
   print("***********************************************************")
   print("t/t/tSMARTPHONE DIRECTORY", flush = False)
   print("\tYou can now perform these operations on this phonebook\n")
   print("1. Add a new contact")
   print("2. Remove an existing contact")
   print("3. Delete all contacts")
   print("4. Search for a contact")
   print("5. Display all contacts")
   print("6. Exit phonebook")
   choice = int(input("Please enter your choice* = "))
   return choice