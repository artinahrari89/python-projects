amounts = [500000 , 2000000 , 12000000 , 500000 , 30000000]

foreign = [0, 0, 1, 0, 1]

for amount, is_foreign in zip(amounts, foreign):

    if amount < 100000:
        continue

    if amount > 20000000 and is_foreign:
        print("critical Fraud Risk")
        break

    if amount > 10000000 or is_foreign:
        print("review")

    else:
        print("normal")