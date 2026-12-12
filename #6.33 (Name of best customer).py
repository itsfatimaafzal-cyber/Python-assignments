#6.33  of PYTHON FOR EVERYONE
def nameOfBestCustomer(sales, customers):
    if not sales or not customers:
        return None

    best_index = 0
    for i in range(1, len(sales)):
        if sales[i] > sales[best_index]:
            best_index = i

    return customers[best_index]


def main():
    sales = []
    customers = []

    while True:
        try:
            price = float(input("Enter purchase price (0 to finish): "))
        except ValueError:
            print("Invalid input. Please enter a numeric price.")
            continue

        if price == 0:
            break

        if price < 0:
            print("Price cannot be negative. Please try again.")
            continue

        name = input("Enter customer name: ").strip()
        if not name:
            print("Customer name cannot be empty. Please try again.")
            continue

        sales.append(price)
        customers.append(name)

    best_customer = nameOfBestCustomer(sales, customers)
    if best_customer is None:
        print("No sales were entered.")
    else:
        print(f"Best customer of the day: {best_customer}")


if __name__ == "__main__":
    main()