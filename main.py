from services.payment_system import PaymentSystem
from models.credit_card import CreditCard
from models.upi import UPI

def get_method(choice):
    if choice == '1':
        return CreditCard()
    
    elif choice == '2':
        return UPI()
    
    else:
        raise ValueError("Invalid payment method.")

    
def main():
    system = PaymentSystem()
    
    while True:
        print("\n===== PAYMENT SYSTEM =====")
        print("1. Add Cash")
        print("2. Refund")
        print("3. Check Balance")
        print("4. Show History")
        print("5. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == '1':
                print("1. Credit Card")
                print("2. UPI")
                method_choice = input("Enter the method choice: ")
                method = get_method(method_choice)
                amount = float(input("Enter the amount to be added: "))
                system.add_cash(amount, method)
            
            elif choice == '2':
                print("1. Credit Card")
                print("2. UPI")
                method_choice = input("Enter the method choice: ")
                method = get_method(method_choice)
                amount = float(input("Enter the amount to be added: "))
                system.refund(amount, method)
            
            elif choice == '3':
                system.get_balance()
            
            elif choice == '4':
                system.show_history()

            elif choice == '5':
                break

            else:
                print("Invalid choice")
        
        except Exception as e:
            print("Error: ",e)


if __name__ == "__main__":
    main()