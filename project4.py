class Product:
    def __init__ (self,product_id,name,price):
        self.product_id=product_id
        self.name=name
        self.price=price

    def __str__(self):
        return f" the id is{self.product_id} name {self.name} price is{self.price}" 

class CartItem:
    def __init__(self,product,quantity=1):
        self.product=product
        self.quantity=int(quantity)

    def get_total_price(self):
        return self.product * self.quantity

    def __str__(self):
        return f"A product {self.product} *quantity {self.quantity} is {self.get_total_price():.2f}" 

class Cart:
    def __init__(self):
        self.items=[]

    def _find_item(self,product_id):
        for item in self.items:
            if item.product.product_id==product_id:
                return item   
        return None

    def add_item(self,product,quantity):
        if quantity <=0:
            print("quantity should be one ") 
            return
        existing=self._find_item(product.product_id) 
        if existing: 
            existing.quantity +=quantity
        else:
            self.items.append(CartItem(product,quantity))
        print(f"Add {product.name} X {quantity} to cart ") 

    def remove_item(self,product_id):
        item=self._find_item(product_id) 
        if item:
            self.items.remove(item)  
            print(f" removed {item.product.name} from cart")
        else:
            print(f"item not foundin cart ")

    def change_quantity(self,product_id,new_qty):
        if new_qty <=0:
            self.remove_item(product_id)
            return
        item=self._find_item(product_id)
        if item:
            item.quantity=new_qty
            print(f"update {item.product.name} quantity to {new_qty}")
        else:
            print("item not found in cart ")

    def calculate_total(self):
        return sum(item.get_total_price()for item in self.items)

    def is_empty(self):
        return len(self.items)==0

    def clear(self):
        self.items.clear()

    def view_Cart(self):
        print("\n your cart ")
        print("-"* 30)
        if self.is_empty():
            print("cart is empty")        
        else :
            for i,item in enumerate(self.items,start=1):
                print(f"{i}.{item}")
            print("-"* 30) 
            print(f"total {self.calculate_total():.2f}") 


class User:
    def __init__(self,name):
        self.name=name
        self.cart=Cart()

    def  add_to_cart(self, product, quantity):
        self.cart.add_item(product, quantity)

    def remove_from_cart(self, product_id):
        self.cart.remove_item(product_id)

    def update_quantity(self, product_id, new_qty):
        self.cart.change_quantity(product_id, new_qty)

    def checkout(self):
        if self.cart.is_empty():
            print("🛍️ Cart is empty. Add items before checkout.")
            return
        print("\n🧾 BILL / INVOICE")
        print("-" * 30)
        for item in self.cart.items:
            print(f"{item.product.name} x {item.quantity} -> ₹{item.get_total_price():.2f}")
        print("-" * 30)
        total = self.cart.calculate_total()
        print(f"Grand Total: ₹{total:.2f}")
        print("✅ Payment successful (demo). Thank you for shopping!")
        self.cart.clear()


# ---------- Demo Inventory ----------
def seed_products():
    return [
        Product(1, "Laptop", 50000),
        Product(2, "Smartphone", 20000),
        Product(3, "Headphones", 1999),
        Product(4, "Keyboard", 1299),
        Product(5, "Mouse", 799),
        Product(6, "USB-C Cable", 299),
    ]


def find_product_by_id(catalog, pid):
    for p in catalog:
        if p.product_id == pid:
            return p
    return None


# ---------- Menu ----------
def main():
    catalog = seed_products()
    user = User(name="Guest")

    while True:
        print("\n" + "=" * 45)
        print("🛒 ONLINE SHOPPING CART SYSTEM")
        print("=" * 45)
        print("1. View Products")
        print("2. Add to Cart")
        print("3. Remove from Cart")
        print("4. Update Quantity in Cart")
        print("5. View Cart")
        print("6. Checkout & Exit")
        print("=" * 45)

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            print("\n📦 Products Available")
            print("-" * 30)
            for p in catalog:
                print(p)

        elif choice == "2":
            try:
                pid = int(input("Enter Product ID to add: "))
                qty = int(input("Enter quantity: "))
            except ValueError:
                print("❌ Please enter valid numbers.")
                continue
            prod = find_product_by_id(catalog, pid)
            if not prod:
                print("❌ Product not found.")
            else:
                user.add_to_cart(prod, qty)

        elif choice == "3":
            try:
                pid = int(input("Enter Product ID to remove: "))
            except ValueError:
                print("❌ Please enter a valid Product ID.")
                continue
            user.remove_from_cart(pid)

        elif choice == "4":
            try:
                pid = int(input("Enter Product ID to update: "))
                qty = int(input("Enter new quantity (0 to remove): "))
            except ValueError:
                print("❌ Please enter valid numbers.")
                continue
            user.update_quantity(pid, qty)

        elif choice == "5":
            user.cart.view_Cart()

        elif choice == "6":
            user.checkout()
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()                            
