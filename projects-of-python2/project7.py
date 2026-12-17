income = float(input("enter your income:"))
installment = float(input("enter the installment amount:"))
debt_history = input("do have any debt history?(yes/no):").lower()
if debt_history == "yes":
    print("request rejected")
else:
    n = (installment / income) * 100

    if 40 < n:
        print("request rejected")
    elif 30 <= n:
        print("need Guarantor")
    else:
        print("verification")
   