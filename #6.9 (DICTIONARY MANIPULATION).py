#6.9 (DICTIONARY MANIPULATION)

tlds = {'Canada': 'ca', 'United States': 'us', 'Mexico': 'mx'}


def show_menu():
    print("\nDictionary Manipulation Options:")
    print("a) Show the abbreviation of a country")
    print("b) Display all key-value pairs in a two-column format")
    print("c) Add a new key-value pair or change an existing value")
    print("d) Create a reversed dictionary (values as keys, keys as values)")
    print("e) Convert all abbreviations to uppercase letters")
    print("q) Quit")


def main():
    global tlds

    while True:
        show_menu()
        choice = input("Enter your choice (a-e or q): ").strip().lower()

        if choice == 'a':
            country = input("Enter country name: ").strip()
            if country in tlds:
                print(f"Abbreviation for {country}: {tlds[country]}")
            else:
                print(f"'{country}' was not found in the dictionary.")

        elif choice == 'b':
            print(f"\n{'Country':<20} {'Abbreviation':<15}")
            print("-" * 35)
            for country, abbr in tlds.items():
                print(f"{country:<20} {abbr:<15}")

        elif choice == 'c':
            country = input("Enter country name: ").strip()
            abbr = input("Enter abbreviation: ").strip()
            existed = country in tlds
            tlds[country] = abbr
            action = "Updated" if existed else "Added"
            print(f"{action} '{country}': '{abbr}'.")
            print("Current dictionary:", tlds)

        elif choice == 'd':
            swapped_tlds = {abbr: country for country, abbr in tlds.items()}
            print("New reversed dictionary:", swapped_tlds)

        elif choice == 'e':
            tlds = {country: abbr.upper() for country, abbr in tlds.items()}
            print("Updated dictionary with uppercase abbreviations:", tlds)

        elif choice == 'q':
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please select a, b, c, d, e, or q.")


if __name__ == "__main__":
    main()