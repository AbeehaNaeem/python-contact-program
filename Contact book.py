print("""What would you like to do?
1. Add Contact
2. Search Contact
3. Delete Contact
4. Display All Contacts
5. Exit""")
Contacts = {}

def add_contact():
    while True:
        contact = input("Enter your contact name or exit to exit: ").lower()
        if contact == "exit":
            break
        contact_number = input("Enter your contact number: ")
        if contact_number.isdigit():
            Contacts[contact] = contact_number
            print("Contact saved")
        else:
            print("Invalid input, please enter a number")


def search_contact():
    while True:
        search = input("Enter contact name you would like to search or exit to exit: ").lower()
        if search == "exit":
            break
        if search not in Contacts:
            print("Contact not found")
            continue
        print(Contacts[search])


def delete_contact():
    while True:
        delete = input("Enter contact name you want to delete or exit to exit: ").lower()
        if delete == "exit":
            break
        elif delete not in Contacts:
            print("Contact not found")
        elif delete in Contacts:
            Contacts.pop(delete)
            print("Contact deleted")
        else:
            print("Invalid input, please enter a name")

def display_all_contacts():
    if not Contacts:
        print("You have no contacts")
        return
    print("All contacts are:")
    for name,number in Contacts.items():
        print("Name:",name, "Number:",number)

def exit_program():
    print("Goodbye")
    exit()

while True:
    user = input("""Press 1 to add contact
    Press 2 to search contact
    Press 3 to delete contact
    Press 4 to display all contacts
    Press 5 to exit program
    What would you like to do:""")

    if user == "1":
        add_contact()
    elif user == "2":
        search_contact()
    elif user == "3":
        delete_contact()
    elif user == "4":
        display_all_contacts()
    elif user == "5":
        exit_program()
    else:
        print("Please enter a number from 1 to 5")



