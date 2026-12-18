incomes = [15000000 , 25000000 , 38000000 , 19000000 , 20000000]
for i in incomes:
    if i < 20000000:
        final_income = i + 2000000
    else:
        final_income = i
    print("your final income:" , final_income)