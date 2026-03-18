phonebook = []
while True:
    command = input("Please enter command (add/delete/search/show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("Please enter your name: ")
        phone = input("Please enter your phone number: ")
        phonebook.append({"name": name, "phone": phone})
