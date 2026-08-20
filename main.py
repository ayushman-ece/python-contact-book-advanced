from contact_book import ContactBook


manager = ContactBook()


while True:

    print("=" * 30)
    print("📱 CONTACT BOOK")
    print("=" * 30)

    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        manager.add_contact()

    elif choice == "2":
        manager.view_contacts()

    elif choice == "3":
        manager.search_contact()

    elif choice == "4":
        manager.delete_contact()

    elif choice == "5":
        print("\n👋 Thank you for using Contact Book!")
        break

    else:
        print("\n❌ Invalid choice.\n")