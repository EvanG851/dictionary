phonebook = []
while True:
    command = input("Please enter command (add/delete/search/show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("Please enter name: ")
        phone = input("Please enter your phone number: ")
        phonebook.append({"name": name, "phone": phone})
    elif command == "delete":
        id = int(input("Please enter your ID: "))
        phonebook.pop(id)
    elif command == "search":
        name = input("Please enter name: ")
        for human in phonebook:
            if name == human["name"]:
                print(f"User {human["name"]} - {human["phone"]}")
                break
        else:
            print("User not found")
    elif command == "show":
        for human in phonebook:
            print(f"{human['name']}, {human['phone']}")