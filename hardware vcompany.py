
class BuildingMaterialsStore:
    def __init__(self):
        self.inventory = {
            'Cement': {'price': 5.0, 'quantity': 150},
            'Lumber': {'price': 3.0, 'quantity': 1000},
            'Bricks': {'price': 0.5, 'quantity': 200000},
            'Paint': {'price': 10.0, 'quantity': 250},
        }
        self.balance = 0.0

    def display_inventory(self):
        print("Available Building Materials:")
        for material, info in self.inventory.items():
            print(f"{material}: ${info['price']} each, {info['quantity']} in stock")

    def purchase_material(self, material, quantity):
        if material not in self.inventory:
            print("Material not found.")
            return
        if self.inventory[material]['quantity'] < quantity:
            print("Not enough stock available.")
            return
        total_cost = self.inventory[material]['price'] * quantity
        self.balance += total_cost
        self.inventory[material]['quantity'] -= quantity
        print(f"Purchased {quantity} of {material} for ${total_cost:.2f}.")

    def check_balance(self):
        print(f"Total balance: ${self.balance:.2f}")

def main():
    store = BuildingMaterialsStore()
    while True:
        store.display_inventory()
        print("\nOptions: 'buy', 'balance', 'exit'")
        choice = input("Enter your choice: ").strip().lower()
        
        if choice == 'buy':
            material = input("Enter the material you want to buy: ").strip()
            quantity = int(input("Enter the quantity: "))
            store.purchase_material(material, quantity)
        elif choice == 'balance':
            store.check_balance()
        elif choice == 'exit':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()