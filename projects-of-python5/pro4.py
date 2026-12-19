# مدیریت برداشت از حساب مشتریان
# یک بانک اطلاعات چهار مشتری را ذخیره کرده است:
# customers = ["Ali", "Sara", "Reza", "Amir"]balances = [500, 1200, 300, 2000]
# برنامه‌ای بنویسید که مبلغ برداشت هر مشتری را از کاربر دریافت کند.
# اگر مبلغ برداشت مثبت و کمتر یا مساوی موجودی حساب باشد، برداشت انجام شده و مبلغ از موجودی کم شود؛ در غیر این صورت برداشت ناموفق اعلام شود.
# نام مشتریانی که برداشت موفق داشته‌اند در لیست successful و سایر مشتریان در لیست failed ذخیره شود.
# در پایان، موجودی جدید تمام حساب‌ها و نام مشتری دارای بیشترین موجودی نمایش داده شود.



customers = ["Ali", "Sara", "Reza", "Amir"]
balances = [500, 1200, 300, 2000]

successful = []
failed = []

for i in range(len(customers)):
    amount = int(input(f'Enter the amount for {customers[i]}: '))

    if 0 < amount <= balances[i]:
        balances[i] = balances[i] - amount
        successful.append(customers[i])
    else:
        failed.append(customers[i])

max_balance = balances[0]
richest_customer = customers[0]

for i in range(len(customers)):
    if balances[i] > max_balance:
        max_balance = balances[i]
        richest_customer = customers[i]

print("Successful withdrawals:", successful)
print("Failed withdrawals:", failed)
print("New balances:", balances)
print("Customer with highest balance:", richest_customer)
print("Highest balance:", max_balance)
