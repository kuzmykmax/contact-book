pythoncontacts = [
    {"name" : "Max", "phone" : "12345"},
    {"name" : "Leo", "phone" : "23456"},
    {"name" : "Mike", "phone" : "34567"}
]
def add_contact(name , phone):
    pythoncontacts.append({"name" : name, "phone" : phone})

def find_contact(name):
    for i in pythoncontacts:
        if name==i["name"]:
            print(f"Name: {i['name']} phone: {i['phone']}")
            return
    print("Contact not found")
def show_all():
    for contact in pythoncontacts:
        print(f"Name: {contact['name']}, Phone: {contact['phone']}")
while True:
    print("\n1 - Add contact")
    print("2 - Find contact")
    print("3 - Show all")
    print("4 - Exit")
    choice = int(input("Choose option "))
    if choice == 1:
        name = input("Name: ")
        phone = input("Phone: ")
        add_contact(name, phone)
    elif choice == 2:
        name = input("Name: ")
        find_contact(name)
    elif choice == 3:
        show_all()
    elif choice == 4:
        break
    else:
        print("You choose wrong option")
