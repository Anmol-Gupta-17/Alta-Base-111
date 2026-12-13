FEE = 2

accountBalance = float(input())
withdrawalAmount = int(input())

remaining = accountBalance - withdrawalAmount - FEE

if (withdrawalAmount > 0 and
        withdrawalAmount % 100 == 0 and
        accountBalance >= withdrawalAmount + FEE):
    print("Transaction Valid: true")
    print(f"Remaining Balance: {remaining:.2f}")
else:
    print("Transaction Valid: false")
