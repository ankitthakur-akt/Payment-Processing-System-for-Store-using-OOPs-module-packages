from datetime import datetime
from utils.formatter import format_method_name

class PaymentSystem():
    def __init__(self):
        self.__balance = 0.0
        self.__history = []
        self.__transaction_id = 1

    def add_cash(self, amount, method):
        if amount < 0:
            raise ValueError("Amount must be positive.")
        
        self.__balance += amount
        method_name = format_method_name(method)

        self.__history.append({
            "ID" : self.__transaction_id,
            "DATE" : datetime.now(),
            "TYPE" : "CREDIT",
            "AMOUNT" : amount, 
            "METHOD" : method_name
        })

        self.__transaction_id  += 1
        print(f"Added ${amount:.2f} via {method_name}")

    def refund(self, amount, method):
        if amount < 0:
            raise ValueError("Refund must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient Balance.")

        self.__balance -= amount
        method_name = format_method_name(method)

        self.__history.append({
            "ID" : self.__transaction_id,
            "DATE" : datetime.now(),
            "TYPE" : "DEBIT",
            "AMOUNT" : amount, 
            "METHOD" : method_name + ' Refund'
        })

        self.__transaction_id  += 1
        print(f"Refunded ${amount:.2f} via {method_name}")
    
    def get_balance(self):
        print(f"Current Balance: ${self.__balance:.2f}")

    def show_history(self):
        headers = ["ID", "Date & Time", "Credit ($)", "Debit ($)", "Balance ($)", "Method"]
        col_widths = [5, 22, 15, 15, 17, 23]

        # Create header row
        header_row = "|"
        for header, width in zip(headers, col_widths):
            header_row += header.center(width) + "|"

        table_width = len(header_row)

        print("\n" + "=" * table_width)
        print("PAYMENT TRANSACTION STATEMENT".center(table_width))
        print("=" * table_width)
        print(header_row)
        print("-" * table_width)

        if not self.__history:
            print("No transactions yet.".center(table_width))
            print("=" * table_width)
            return

        running_balance = 0.0

        for record in self.__history:

            date_str = record["DATE"].strftime("%d-%m-%Y %I:%M %p")

            credit = ""
            debit = ""

            if record["TYPE"] == "CREDIT":
                running_balance += record["AMOUNT"]
                credit = f"{record['AMOUNT']:.2f}"

            else:
                running_balance -= record["AMOUNT"]
                debit = f"{record['AMOUNT']:.2f}"

            row = (
                f"|{str(record['ID']).center(col_widths[0])}|"
                f"{' ' + date_str.ljust(col_widths[1]-1)}|"
                f"{credit.rjust(col_widths[2]-1) + ' '}|"
                f"{debit.rjust(col_widths[3]-1) + ' '}|"
                f"{f'{running_balance:.2f}'.rjust(col_widths[4]-1) + ' '}|"
                f"{('  ' + record['METHOD']).ljust(col_widths[5])}|"
            )

            print(row)

        print("=" * table_width)
                