from products import ProductCatalog
from cart import ShoppingCart

def main():
    catalog = ProductCatalog()
    cart = ShoppingCart(catalog)

    while True:
        print("\n--- МАГАЗИН ---")
        print("1. Каталог товаров")
        print("2. Корзина")
        print("3. Оформить заказ")
        print("4. Выход")
        
        choice = input("Выберите действие (1-4): ").strip()

        if choice == '1':
            print("\n--- КАТАЛОГ ---")
            for name, info in catalog.get_all_products().items():
                print(f"{name} | Цена: {info['price']} | Остаток: {info['stock']}")
            
            name = input("Что добавить в корзину? ").strip()
            try:
                qty = int(input("Количество: "))
                cart.add_to_cart(name, qty)
                print(f"'{name}' добавлен в корзину.")
            except ValueError as e:
                print(f"Ошибка: {e}")

        elif choice == '2':
            if not cart.items:
                print("Корзина пуста.")
            else:
                print("\n--- ВАША КОРЗИНА ---")
                for name, qty in cart.items.items():
                    print(f"{name} x {qty}")
                print(f"ИТОГО: {cart.get_total_price()} руб.")

        elif choice == '3':
            try:
                total = cart.checkout()
                print(f"Заказ успешно оформлен! С вас {total} руб.")
            except ValueError as e:
                print(f"Ошибка при оформлении: {e}")

        elif choice == '4':
            print("Выход.")
            break
        else:
            print("Неверный ввод.")

if __name__ == "__main__":
    main()