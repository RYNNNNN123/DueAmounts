def calculate_due_amount(bill_amount, paid_amount):
    return paid_amount - bill_amount

total_bill = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid: "))

change_to_return = calculate_due_amount(total_bill, amount_paid)
print("Amount to return:", change_to_return)