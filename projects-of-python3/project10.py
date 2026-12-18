customers = ["Ali", "Sara", "Reza", "Mina"]
balances = [5000000, 200000, 8000000, 1000000]
withdrawals = [1000000, 500000, 3000000, 1000000]

failed = []

for i in range(len(customers)):
    if balances[i] >= withdrawals[i]:
        balances[i] = balances[i] - withdrawals[i]
    else:
        failed.append(customers[i])

print("your account balance:")
for name, balance in zip(customers, balances):
    print(f"{name} balance is: {balance}")

print("unsuccessful:", failed)