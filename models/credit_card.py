from models.payment_method import PaymentMethod

class CreditCard(PaymentMethod):
    def pay(self, amount):
        return f"Added ${amount:.2f} via Credit Card."