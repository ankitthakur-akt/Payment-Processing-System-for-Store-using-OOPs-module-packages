from models.payment_method import PaymentMethod

class UPI(PaymentMethod):
    def pay(self, amount):
        return f"Added ${amount} via UPI."