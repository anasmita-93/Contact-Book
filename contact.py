contact_book = {}

while True:
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter Your Choice: ")
    if choice == "5":
        break
    elif choice == "1":
        Name = input("Enter the Name:")
        Number = input("Enter the Number:")
        contact_book[Name] = Number
        print("Contact Saved Sucessfully! ")
    
    elif choice == "2":
        if not contact_book:
            print("No Contact Saved!")
        else:
            for Name, Number in contact_book.items():
                print(Name, Number)
    elif choice == "3":
        search_name = input("Enter the name you want to find:")
        if search_name in contact_book:
            print(contact_book[search_name])
        else:
            print("Number not Found!")
    elif choice == "4":
        dname = input("Enter the name you want to delete: ")
        if dname in contact_book:
            del contact_book[dname]
            print("Number Deleted!")
        else:
            print("Number Not Found!")