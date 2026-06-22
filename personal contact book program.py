contacts = []
def add_contact(contact, phone_number):
    contacts.append({'contact': contact, 'phone_number' : phone_number})
def view_all_contacts():
    for contact in contacts:
        print(f'contact: {contact["contact"]}, phone_number: {contact["phone_number"]}')
def search_contact(searched_contact):
    for contact in contacts:
        if searched_contact == contact["contact"]:
            print(f'contact: {contact["contact"]}, phone_number: {contact["phone_number"]}')
def delete_contact(deleted_contact):
    for contact in contacts:
        if deleted_contact == contact["contact"]:
            contacts.remove(contact)
        
def main():
    while True:
        print('\nContact book')
        print('1. Add a contact')
        print('2. View all contacts')
        print('3. Search contact')
        print('4. Delete contact')
        print('5. Exit')
        choice = input('\nWhat is your choice: ')
        if choice == '1':
            contact = input('Enter contact name: ')
            phone_number = input('Enter phone_number: ')
            add_contact(contact, phone_number)
        elif choice == '2':
            view_all_contacts()
        elif choice == '3':
            searched_contact = input('Enter contact name you want to search for: ')
            search_contact(searched_contact)
        elif choice == '4':
            deleted_contact = input('Enter contact name you would like to delete: ')
            delete_contact(deleted_contact)
            print('Contact deleted!')
main()