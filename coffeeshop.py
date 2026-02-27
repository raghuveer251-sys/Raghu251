class CoffeeShop:
    def __init__(self):
        self.menu = {
            "Coffee": 40,
            "Tea": 20,
            "Beverage": 60,
            "Snacks": 80
        }
        self.total_bill = 0

    def show_menu(self):
        print("\n Welcome to Python Coffee Shop ")
        print("\nMenu:")
        for item, price in self.menu.items():
            print(f"{item} - ₹{price}")

    def take_order(self):
        while True:
            item = input("\nEnter item name (or 'done' to finish): ").title()

            if item == "Done":
                break

            if item in self.menu:
                quantity = int(input(f"Enter quantity of {item}: "))
                cost = self.menu[item] * quantity
                self.total_bill += cost
                self.total_bill_withGST =self.total_bill + self.total_bill * 0.05#add GST 5%
                print(f"Added {quantity} {item}(s) - ₹{cost}")
            else:
                print(" Item not available.")

    def show_bill(self):
        print("\n Final Bill")
        print(f"Total Amount to Pay including GST 5%: ₹{self.total_bill_withGST}")
        print(" Thank you! Visit again.")



shop = CoffeeShop()
shop.show_menu()
shop.take_order()
shop.show_bill()
